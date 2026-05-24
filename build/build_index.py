from __future__ import annotations

"""Build the MkDocs site and host the MkDocs page-content hook."""

from pathlib import Path
import os
import shutil
import stat
import subprocess
import sys

from bs4 import BeautifulSoup, NavigableString, Tag


ROOT = Path(__file__).resolve().parent.parent
INDEX_CONFIG_DIR = ROOT / "build" / "index_config"
MKDOCS_CONFIG = INDEX_CONFIG_DIR / "mkdocs.yml"

CALLOUT_KIND_MAP = {
    "info": "info",
    "warning": "warning",
    "danger": "danger",
    "failure": "danger",
    "success": "success",
    "note": "primary",
}


def _on_rm_error(func, path, exc_info) -> None:  # noqa: ANN001
    try:
        os.chmod(path, stat.S_IWRITE)
        func(path)
    except Exception:
        print(f"Skipped (in use/no permission): {path}")


def _remove_path(path: Path) -> None:
    if path.is_dir():
        shutil.rmtree(path, onerror=_on_rm_error)
    elif path.exists():
        try:
            path.unlink()
        except PermissionError:
            _on_rm_error(os.unlink, str(path), None)


def _append_classes(tag: Tag, *classes: str) -> None:
    existing = list(tag.get("class", []))
    for cls in classes:
        if cls not in existing:
            existing.append(cls)
    if existing:
        tag["class"] = existing


def _normalize_node(node: Tag, soup: BeautifulSoup) -> None:
    if node.name == "p":
        _append_classes(node, "card-text")
    if node.name == "img":
        _append_classes(node, "img-fluid", "rounded", "mb-4", "d-block", "mx-auto")
    if node.name == "video":
        _append_classes(node, "img-fluid", "rounded", "mb-3", "d-block", "mx-auto")

    for img in node.find_all("img"):
        _append_classes(img, "img-fluid", "rounded", "mb-4", "d-block", "mx-auto")

    for video in node.find_all("video"):
        _append_classes(video, "img-fluid", "rounded", "mb-3", "d-block", "mx-auto")

    for p in node.find_all("p"):
        _append_classes(p, "card-text")

    for li in node.find_all("li"):
        for paragraph in [child for child in li.children if isinstance(child, Tag) and child.name == "p"]:
            _append_classes(paragraph, "card-text")

    callouts: list[Tag] = []
    if "admonition" in node.get("class", []):
        callouts.append(node)
    callouts.extend(node.find_all("div", class_="admonition"))
    for callout in callouts:
        classes = callout.get("class", [])
        kind = next((CALLOUT_KIND_MAP[cls] for cls in classes if cls in CALLOUT_KIND_MAP), "info")
        callout["class"] = ["bd-callout", f"bd-callout-{kind}"]
        title = callout.find("p", class_="admonition-title")
        if title is not None:
            title.name = "h6"
            title.attrs.pop("class", None)

    detail_nodes: list[Tag] = []
    if node.name == "details":
        detail_nodes.append(node)
    detail_nodes.extend(node.find_all("details"))
    for details in detail_nodes:
        details["class"] = ["foldable"]

    pre_nodes: list[Tag] = []
    if node.name == "pre":
        pre_nodes.append(node)
    pre_nodes.extend(node.find_all("pre"))
    for pre in pre_nodes:
        code = pre.find("code")
        if code is None:
            continue
        code_classes = code.get("class", [])
        language_class = next((cls for cls in code_classes if cls.startswith("language-")), "language-text")
        pre["class"] = [language_class]
        pre["tabindex"] = "0"


def on_page_content(html: str, page, config, files):  # noqa: ANN001
    soup = BeautifulSoup(html, "html.parser")
    output = BeautifulSoup("", "html.parser")

    current_card: Tag | None = None
    current_body: Tag | None = None
    current_title = ""

    def close_current_card() -> None:
        nonlocal current_card, current_body, current_title
        if current_card is None:
            return
        footer = output.new_tag("div", attrs={"class": "card-footer text-muted"})
        footer.string = f"End of {current_title}"
        current_card.append(footer)
        output.append(current_card)
        current_card = None
        current_body = None
        current_title = ""

    def open_card(title_text: str, anchor: str | None) -> None:
        nonlocal current_card, current_body, current_title
        current_title = title_text
        current_card = output.new_tag("div", attrs={"class": "card mb-4"})
        current_body = output.new_tag("div", attrs={"class": "card-body section-content"})
        if anchor:
            current_body["id"] = anchor
        title = output.new_tag("h3", attrs={"class": "card-title"})
        title.string = title_text
        current_body.append(title)
        current_card.append(current_body)

    for node in list(soup.contents):
        if isinstance(node, NavigableString):
            if not str(node).strip():
                continue
            if current_body is None:
                open_card(getattr(page, "title", None) or config.site_name, None)
            current_body.append(node)
            continue

        if node.name == "h1":
            close_current_card()
            open_card(node.get_text(" ", strip=True), node.get("id"))
            continue

        if current_body is None:
            open_card(getattr(page, "title", None) or config.site_name, None)

        _normalize_node(node, soup)
        current_body.append(node)

    close_current_card()
    return str(output)


def _format_generated_html(site_dir: Path) -> None:
    preserve_inline_blocks = [
        "p",
        "li",
        "td",
        "th",
        "summary",
        "h1",
        "h2",
        "h3",
        "h4",
        "h5",
        "h6",
        "pre",
        "code",
    ]
    for html_path in site_dir.rglob("*.html"):
        original = html_path.read_text(encoding="utf-8")
        soup = BeautifulSoup(original, "html.parser", preserve_whitespace_tags=preserve_inline_blocks)
        preserved_blocks: list[str] = []
        for index, pre in enumerate(soup.find_all("pre")):
            placeholder = f"__PRESERVE_PRE_BLOCK_{index}__"
            preserved_blocks.append(str(pre))
            pre.replace_with(placeholder)

        formatted = soup.prettify()
        for index, block in enumerate(preserved_blocks):
            formatted = formatted.replace(f"__PRESERVE_PRE_BLOCK_{index}__", block)
        if not formatted.endswith("\n"):
            formatted += "\n"
        html_path.write_text(formatted, encoding="utf-8")


def _sync_site_assets(site_dir: Path) -> None:
    source_assets = ROOT / "docs" / "assets"
    target_assets = site_dir / "assets"
    if target_assets.exists():
        _remove_path(target_assets)
    shutil.copytree(source_assets, target_assets)


def _sync_site_root_static(site_dir: Path) -> None:
    static_items = ["css", "vendor", "extra.css"]
    for name in static_items:
        target = site_dir / name
        if target.exists():
            _remove_path(target)

        source = INDEX_CONFIG_DIR / name
        if source.is_dir():
            shutil.copytree(source, target)
        else:
            shutil.copy2(source, target)


def _remove_unused_output(site_dir: Path) -> None:
    removable_paths = [
        site_dir / "404.html",
        site_dir / "sitemap.xml",
        site_dir / "sitemap.xml.gz",
        site_dir / "search",
    ]
    for removable in removable_paths:
        if removable.exists():
            _remove_path(removable)


def main() -> int:
    mkdocs = shutil.which("mkdocs")
    cmd: list[str]
    if mkdocs is not None:
        cmd = [mkdocs, "build", "--clean", "-f", str(MKDOCS_CONFIG)]
    else:
        cmd = [sys.executable, "-m", "mkdocs", "build", "--clean", "-f", str(MKDOCS_CONFIG)]

    result = subprocess.run(cmd, cwd=ROOT, check=False)
    if result.returncode != 0:
        print(
            "MkDocs build failed. Install the docs toolchain first:\n"
            "  pip install -r docs-requirements.txt",
            file=sys.stderr,
        )
        return result.returncode

    site_dir = ROOT / "site"
    _sync_site_assets(site_dir)
    _sync_site_root_static(site_dir)
    _remove_unused_output(site_dir)
    _format_generated_html(site_dir)
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
