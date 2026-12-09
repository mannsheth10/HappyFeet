"""Check the OpenRefine exports before the analysis workflow uses them.

This is the first step of the second workflow in the Snakefile. It makes sure the three cleaned
files are where integrate.py expects them, that each one has a fips column with
one 5 digit code per row, and it saves a SHA-256 checksum for each file so we
have a record of exactly which cleaned data the results came from.

Input:  data/processed/county_income_2024_cleaned.csv
        data/processed/fea_clean.csv
        data/processed/places_county_2025_clean.csv
Output: data/processed/cleaned_manifest.json

Run from the repository root:  python scripts/check_cleaned.py
"""
from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import json

ROOT = Path(__file__).resolve().parent.parent
PROCESSED = ROOT / "data" / "processed"

CLEANED = {
    "county_income_2024_cleaned.csv": "data/openrefine_history/county_income_operations.json",
    "fea_clean.csv": "data/openrefine_history/fea_operations.json",
    "places_county_2025_clean.csv": "data/openrefine_history/places_operations.json",
}


def main() -> None:
    manifest = {"checked_utc": datetime.now(timezone.utc).isoformat(), "files": []}
    problems = []

    for name, recipe in CLEANED.items():
        path = PROCESSED / name
        if not path.exists():
            problems.append(f"{name} is missing, export it from OpenRefine using {recipe}")
            continue

        with path.open(newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        fips = [r.get("fips", "") for r in rows]

        if not rows or "fips" not in rows[0]:
            problems.append(f"{name} has no fips column")
        elif not all(len(x) == 5 and x.isdigit() for x in fips):
            problems.append(f"{name} has fips codes that aren't 5 digits (leading zeros lost?)")
        elif len(set(fips)) != len(fips):
            problems.append(f"{name} has duplicate fips codes")

        manifest["files"].append({
            "file": f"data/processed/{name}",
            "openrefine_recipe": recipe,
            "rows": len(rows),
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        })
        print(f"{name}: {len(rows)} rows")

    if problems:
        raise SystemExit("Cleaned data check failed:\n  " + "\n  ".join(problems))

    (PROCESSED / "cleaned_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print("Cleaned files look good, checksums saved to data/processed/cleaned_manifest.json")


if __name__ == "__main__":
    main()
