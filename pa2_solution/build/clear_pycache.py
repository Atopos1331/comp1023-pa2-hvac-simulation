import os
import shutil
import stat

def _on_rm_error(func, path, exc_info):
    try:
        os.chmod(path, stat.S_IWRITE)
        func(path)
    except Exception:
        print(f"Skipped (in use/no permission): {path}")

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    source_dir = os.path.abspath(os.path.join(script_dir, ".."))

    for root, dirs, files in os.walk(source_dir, topdown=True):
        if "__pycache__" in dirs:
            pycache_path = os.path.join(root, "__pycache__")
            shutil.rmtree(pycache_path, onerror=_on_rm_error)
            dirs.remove("__pycache__") 
            print(f"Deleted: {pycache_path}")

if __name__ == "__main__":
    main()