"""Reproduce the portfolio and fail fast if any data, SQL, or model check fails."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
for path in sorted((ROOT / "projects").glob("*/analysis.py")):
    print(f"\n--- {path.parent.name} ---", flush=True)
    subprocess.run([sys.executable, str(path)], check=True)
print("\nAll projects completed successfully.")
