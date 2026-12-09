"""Unzips the Food Environment Atlas download so it can be opened in OpenRefine.

OpenRefine needs StateAndCountyData.csv by itself instead of the zip, so this
puts the files in data/raw/fea_county_2025/. We still keep the zip since that is
the file the checksum is for.

Input: data/raw/fea_county_2025.zip which comes from acquire_fea.py
Output: data/raw/fea_county_2025/StateAndCountyData.csv plus the variable list and readme

Run from the main folder of the repo: python scripts/extract_fea.py
"""
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parent.parent
ZIP_FILE = ROOT / "data" / "raw" / "fea_county_2025.zip"
OUT_DIR = ROOT / "data" / "raw" / "fea_county_2025"


def main() -> None:
    if not ZIP_FILE.exists():
        raise SystemExit(f"{ZIP_FILE} is missing, run scripts/acquire_fea.py first")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(ZIP_FILE) as z:
        z.extractall(OUT_DIR)
        names = z.namelist()

    for name in names:
        print(f"Extracted {OUT_DIR.relative_to(ROOT) / name}")


if __name__ == "__main__":
    main()
