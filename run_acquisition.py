"""Workflow 1: data acquisition, up to the OpenRefine step.

Runs each stage script in order and stops if one fails. Every acquisition script
downloads its file the first time and writes a manifest with a SHA-256 checksum.
If the file is already in data/raw it just checks the checksum against the manifest.

After this finishes, clean the three raw files in OpenRefine with the saved
recipes (see the Reproducing section of the README), then run run_analysis.py.

Usage (from the repository root):  python run_acquisition.py
"""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent

STEPS = [
    ("Acquire Census ACS income and poverty data", "scripts/acquire_census.py"),
    ("Acquire CDC PLACES health data", "scripts/acquire_places.py"),
    ("Acquire USDA Food Environment Atlas data", "scripts/acquire_fea.py"),
    ("Unzip the Food Atlas CSV for OpenRefine", "scripts/extract_fea.py"),
]


def main() -> None:
    for i, (label, script) in enumerate(STEPS, start=1):
        print(f"\n[{i}/{len(STEPS)}] {label}  ({script})", flush=True)
        result = subprocess.run([sys.executable, script], cwd=ROOT)
        if result.returncode != 0:
            sys.exit(f"Stopped: {script} failed")

    print("\nAcquisition done. Next: clean the raw files in OpenRefine, then run run_analysis.py")


if __name__ == "__main__":
    main()
