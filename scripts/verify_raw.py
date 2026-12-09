"""Check every raw file against the SHA-256 checksum saved in its manifest.

The acquire scripts write a manifest the first time they download a file. This
script recomputes each checksum and stops with an error if any file has changed.

Input:  data/raw/*_manifest.json and the raw files they describe
Output: prints one line per file (the Snakefile saves it to logs/raw_checksums.txt)

Run from the repository root:  python scripts/verify_raw.py
"""
from pathlib import Path
import hashlib
import json
import sys

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"

FILES = {
    "acs5_county_2024.csv": "acs5_manifest.json",
    "places_county_2025.csv": "places_manifest.json",
    "fea_county_2025.zip": "fea_manifest.json",
}


def main() -> None:
    failed = []
    for data_file, manifest_file in FILES.items():
        expected = json.loads((RAW / manifest_file).read_text())["sha256"]
        actual = hashlib.sha256((RAW / data_file).read_bytes()).hexdigest()
        status = "OK" if actual == expected else "MISMATCH"
        print(f"{status}  {data_file}  {actual}")
        if status != "OK":
            failed.append(data_file)

    if failed:
        sys.exit("Checksum mismatch for: " + ", ".join(failed))


if __name__ == "__main__":
    main()
