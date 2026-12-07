
import subprocess
import sys
from pathlib import Path

# Find the project root directory
project_root = Path(__file__).resolve().parents[1]

# List of pipeline stages
scripts = [
    "prepare_data.py",
    "validate_data.py",
    "analyze_data.py",
    "visualize_data.py"
]

# Execute each stage one by one
for script in scripts:
    script_path = project_root / "src" / script

    print(f"\nRunning: {script}", flush=True)

    subprocess.run(
        [sys.executable, str(script_path)],
        cwd=project_root,
        check=True
    )

print("\nPipeline completed successfully!")
