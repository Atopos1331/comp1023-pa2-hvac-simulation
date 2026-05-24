import os
import subprocess
import shutil
from pathlib import Path

# Get the directory of the current script
script_dir = Path(__file__).parent.resolve()

# Run clear_pycache.py
subprocess.run(['python', str(script_dir / 'clear_pycache.py')])

# Run build_skeleton.py
subprocess.run(['python', str(script_dir / 'build_skeleton.py')])

# Compress ../pa2_skeleton to ../docs/assets/pa2_skeleton.zip
skeleton_dir = script_dir.parent / 'pa2_skeleton'
output_zip = script_dir.parent / 'docs' / 'assets' / 'pa2_skeleton.zip'
shutil.make_archive(str(output_zip.with_suffix('')), 'zip', skeleton_dir.parent, skeleton_dir.name)
print(f"Created: {output_zip}")

# Compress ../pa2_solution to ../docs/assets/pa2_solution.zip
solution_dir = script_dir.parent / 'pa2_solution'
output_zip = script_dir.parent / 'docs' / 'assets' / 'pa2_solution.zip'
shutil.make_archive(str(output_zip.with_suffix('')), 'zip', solution_dir.parent, solution_dir.name)
print(f"Created: {output_zip}")

# Build the MkDocs documentation site
subprocess.run(['python', str(script_dir / 'build_index.py')])
