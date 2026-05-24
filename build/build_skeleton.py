"""Rebuild pa2_skeleton from pa2_solution.

This script copies the solution package, stubs all student task functions with
``pass``, removes instructor-only folders, and renames the encrypted reference
package from ``sample_modules`` to ``encrypted_solution``.
"""

import argparse
import ast
import os
import stat
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SOURCE = ROOT / "pa2_solution"
DEFAULT_OUTPUT = ROOT / "pa2_skeleton"

TASK_FUNCTIONS: dict[Path, set[str]] = {
    Path("app.py"): {
        "init_test_state",
    },
    Path("core/state/floor_map.py"): {
        "check_doors",
        "_flood_fill",
        "_assign_room_types",
        "get_conductivity_mask",
    },
    Path("core/state/ac.py"): {
        "ACUnit.get_temperature_change",
        "ACUnit.get_energy_consumption",
    },
    Path("core/simulation.py"): {
        "_ac_injection",
    },
    Path("core/scoring.py"): {
        "_build_weight_lookup",
        "get_room_type_weight_mask",
        "compute_comfort_score",
    },
    Path("core/optimization.py"): {
        "Optimizer._evaluate",
        "Optimizer.optimize_greedy",
        "Optimizer.optimize_schedule_greedy",
    },
}

APP_PARTIAL_MARKER = "####### Please modify in the area"

TEXT_EXTENSIONS = {
    ".py",
    ".md",
    ".txt",
    ".html",
    ".css",
    ".js",
    ".json",
    ".toml",
    ".yml",
    ".yaml",
    ".bat",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build pa2_skeleton from pa2_solution.")
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE, help="Solution directory to copy from.")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="Skeleton directory to overwrite.")
    return parser.parse_args()


def ignore_copy_patterns(_dir: str, names: list[str]) -> list[str]:
    ignored = []
    for name in names:
        if name in {"__pycache__", ".pytest_cache", ".git"}:
            ignored.append(name)
    return ignored


def on_rm_error(func, path: str, _exc_info) -> None:
    os.chmod(path, stat.S_IWRITE)
    func(path)


def ensure_safe_paths(source: Path, output: Path) -> None:
    source = source.resolve()
    output = output.resolve()
    if not source.exists():
        raise FileNotFoundError(f"Source directory not found: {source}")
    if source == output:
        raise ValueError("Source and output directories must be different.")
    if source == ROOT or output == ROOT:
        raise ValueError("Refusing to use the workspace root as source or output.")


def recreate_output_tree(source: Path, output: Path) -> None:
    if output.exists():
        shutil.rmtree(output, onerror=on_rm_error)
    shutil.copytree(source, output, ignore=ignore_copy_patterns)


def iter_target_functions(
    nodes: list[ast.stmt],
    target_names: set[str],
    prefix: str = "",
) -> list[tuple[str, ast.FunctionDef | ast.AsyncFunctionDef]]:
    targets: list[tuple[str, ast.FunctionDef | ast.AsyncFunctionDef]] = []
    for node in nodes:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            qualname = f"{prefix}.{node.name}" if prefix else node.name
            if qualname in target_names:
                targets.append((qualname, node))
        elif isinstance(node, ast.ClassDef):
            class_prefix = f"{prefix}.{node.name}" if prefix else node.name
            targets.extend(iter_target_functions(node.body, target_names, class_prefix))
    return targets


def stub_task_functions(file_path: Path, function_names: set[str]) -> int:
    source = file_path.read_text(encoding="utf-8")
    tree = ast.parse(source)
    lines = source.splitlines(keepends=True)

    edits: list[tuple[int, int, str]] = []
    found_names: set[str] = set()

    for qualname, node in iter_target_functions(tree.body, function_names):
        if not node.body:
            continue

        found_names.add(qualname)
        indent = " " * (node.col_offset + 4)
        body_start = node.body[0].lineno
        body_end = node.end_lineno or body_start

        if (
            isinstance(node.body[0], ast.Expr)
            and isinstance(getattr(node.body[0], "value", None), ast.Constant)
            and isinstance(node.body[0].value.value, str)
        ):
            doc_end = node.body[0].end_lineno or node.body[0].lineno
            body_start = doc_end + 1

        replacement = f"{indent}pass\n"
        edits.append((body_start, body_end, replacement))

    missing = function_names - found_names
    if missing:
        missing_str = ", ".join(sorted(missing))
        raise ValueError(f"Missing task functions in {file_path}: {missing_str}")

    for start, end, replacement in sorted(edits, key=lambda item: item[0], reverse=True):
        start_index = max(0, start - 1)
        end_index = max(0, end)
        lines[start_index:end_index] = [replacement]

    file_path.write_text("".join(lines), encoding="utf-8")
    return len(edits)


def stub_marked_regions(file_path: Path) -> int:
    lines = file_path.read_text(encoding="utf-8").splitlines(keepends=True)
    start_indexes = [i for i, line in enumerate(lines) if "below #######" in line and APP_PARTIAL_MARKER in line]
    end_indexes = [i for i, line in enumerate(lines) if "above #######" in line and APP_PARTIAL_MARKER in line]

    if len(start_indexes) != len(end_indexes):
        raise ValueError(f"Mismatched modify markers in {file_path}")

    replacements = 0
    for start, end in zip(reversed(start_indexes), reversed(end_indexes)):
        if end <= start:
            raise ValueError(f"Invalid modify marker order in {file_path}")
        indent = lines[start][: len(lines[start]) - len(lines[start].lstrip(" "))]
        lines[start + 1 : end] = [f"{indent}pass\n"]
        replacements += 1

    file_path.write_text("".join(lines), encoding="utf-8")
    return replacements


def remove_instructor_only_dirs(output: Path) -> None:
    for relative in (Path("build"), Path("test_hidden")):
        target = output / relative
        if target.exists():
            shutil.rmtree(target, onerror=on_rm_error)


def rename_encrypted_reference(output: Path) -> None:
    old_dir = output / "sample_modules"
    new_dir = output / "encrypted_solution"
    if old_dir.exists():
        if new_dir.exists():
            shutil.rmtree(new_dir, onerror=on_rm_error)
        old_dir.rename(new_dir)

    for path in output.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in TEXT_EXTENSIONS:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        new_text = text.replace("sample_modules", "encrypted_solution")
        if new_text != text:
            path.write_text(new_text, encoding="utf-8")


def main() -> None:
    args = parse_args()
    source = args.source.resolve()
    output = args.output.resolve()

    ensure_safe_paths(source, output)
    recreate_output_tree(source, output)

    total_stubbed = 0
    for relative_path, function_names in TASK_FUNCTIONS.items():
        total_stubbed += stub_task_functions(output / relative_path, function_names)
    total_stubbed += stub_marked_regions(output / "app.py")

    remove_instructor_only_dirs(output)
    rename_encrypted_reference(output)

    print(f"Built skeleton at {output}")
    print(f"Stubbed {total_stubbed} task function(s).")


if __name__ == "__main__":
    main()
