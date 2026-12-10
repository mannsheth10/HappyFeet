"""Checks every raw file against the SHA-256 checksum saved in its manifest.

The acquire scripts save a manifest the first time they download something. This
recomputes the checksums and stops with an error if a file is different.
Snakemake saves what it prints to logs/raw_checksums.txt.

Run from the main folder of the repo: python scripts/verify_raw.py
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
        data = (RAW / data_file).read_bytes()
        actual = hashlib.sha256(data).hexdigest()
        status = "OK" if actual == expected else "MISMATCH"
        # The Census csv was first saved on Windows with \r\n line endings and git
        # stores it with \n, so its manifest checksum is for the \r\n version.
        if status == "MISMATCH" and data_file.endswith(".csv") and b"\r\n" not in data:
            if hashlib.sha256(data.replace(b"\n", b"\r\n")).hexdigest() == expected:
                status = "OK"
                actual += " matches with windows line endings"
        print(f"{status}  {data_file}  {actual}")
        if status != "OK":
            failed.append(data_file)

    if failed:
        sys.exit("Checksum mismatch for: " + ", ".join(failed))


if __name__ == "__main__":
    main()
