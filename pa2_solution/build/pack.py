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

    # Step 0: Run clear_pycache.py
    subprocess.run(["python", os.path.join(script_dir, "clear_pycache.py")], check=True)

    # Step 1: Create sample_modules folder and copy files
    source_dir = os.path.join(script_dir, "../")
    dest_dir = os.path.join(script_dir, "sample_modules")
    
    if os.path.exists(dest_dir):
        shutil.rmtree(dest_dir, onerror=_on_rm_error)
    os.makedirs(dest_dir)
    
    # Copy core folder, ignoring __pycache__
    def ignore_pycache(dir, files):
        return [f for f in files if f == "__pycache__"]
    
    shutil.copytree(
        os.path.join(source_dir, "core"),
        os.path.join(dest_dir, "core"),
        ignore=ignore_pycache
    )
    
    # Copy app.py
    shutil.copy(os.path.join(source_dir, "app.py"), os.path.join(dest_dir, "app.py"))
    
    # Step 2: Replace import statement in app.py
    app_file = os.path.join(dest_dir, "app.py")
    with open(app_file, "r", encoding="utf-8") as f:
        content = f.read()
    
    content = content.replace("from core import *", "from .core import *")
    
    with open(app_file, "w", encoding="utf-8") as f:
        f.write(content)
    
    # Step 2.5: Run clear_pycache.py to ensure no stale files are included
    clear_pycache_script = os.path.join(script_dir, "clear_pycache.py")
    subprocess.run(["python", clear_pycache_script], check=True)

    # Step 3: Run pyarmor obfuscation
    cmd = [
        "pyarmor", "gen",
        "--platform", "windows.x86_64",
        "--platform", "windows.x86",
        "--platform", "linux.x86_64",
        "--platform", "linux.x86",
        "--platform", "linux.aarch64",
        "--platform", "linux.armv7",
        "--platform", "darwin.x86_64",
        "--platform", "darwin.arm64", # support multiple platforms for students using different OS and architectures
        "--platform", "darwin.aarch64",
        "--platform", "freebsd.x86_64",
        "--platform", "alpine.x86_64",
        "--platform", "alpine.aarch64",
        "--platform", "android.x86_64",
        "--platform", "android.x86",
        "--platform", "android.aarch64",
        "--platform", "android.armv7",
        "-O", "./", # Directly output to the project root directory
        "-r", # recursive to include all files in sample_modules
        "-i", # correctly handle importing the encrypted library for obfuscated modules
        "build/sample_modules/", # input folder
        "--enable-jit"
    ]
    
    subprocess.run(cmd, check=True, cwd=source_dir)

    # Step 4: Clean up the temporary "sample_modules" folder
    shutil.rmtree(dest_dir, onerror=_on_rm_error)

if __name__ == "__main__":
    main()