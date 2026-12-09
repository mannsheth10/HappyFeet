"""Workflow 2: from the cleaned OpenRefine exports to the final results.

Runs each stage script in order and stops if one fails:
check the cleaned files, merge them, then run the analysis and make the figures.

Usage (from the repository root):  python run_analysis.py
"""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent

STEPS = [
    ("Check the cleaned OpenRefine exports", "scripts/check_cleaned.py"),
    ("Merge the three datasets on FIPS", "scripts/integrate.py"),
    ("Exploratory stats and figures", "scripts/explore.py"),
    ("Correlations and triple burden counties", "scripts/analyze_correlations.py"),
    ("Regression models", "scripts/analyze_regression.py"),
    ("Final report figures", "scripts/make_figures.py"),
]


def main() -> None:
    for i, (label, script) in enumerate(STEPS, start=1):
        print(f"\n[{i}/{len(STEPS)}] {label}  ({script})", flush=True)
        result = subprocess.run([sys.executable, script], cwd=ROOT)
        if result.returncode != 0:
            sys.exit(f"Stopped: {script} failed")

    print("\nAnalysis done. Results are in results/ and results/figures/")


if __name__ == "__main__":
    main()
