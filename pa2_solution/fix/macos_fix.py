import shutil
import os
import subprocess
import stat


def _on_rm_error(func, path, exc_info):
    try:
        os.chmod(path, stat.S_IWRITE)
        func(path)
    except Exception:
        print(f"Skipped (in use/no permission): {path}")

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.abspath(os.path.join(script_dir, ".."))
    
    target_platforms = {"darwin_aarch64", "darwin_arm64", "darwin_x86_64"}

    for root, dirs, files in os.walk(parent_dir):
        platform_name = os.path.basename(root)
        if platform_name in target_platforms:
            so_path = os.path.join(root, "pyarmor_runtime.so")
            if os.path.exists(so_path):
                # Remove extended attributes
                subprocess.run(["xattr", "-cr", so_path], check=False)
                # Force codesign
                subprocess.run(["codesign", "--force", "--deep", "--sign", "-", so_path], check=False)
                print(f"Fixed macOS runtime: {so_path}")

if __name__ == "__main__":
    main()