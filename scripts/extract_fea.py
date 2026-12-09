"""Unzip the Food Environment Atlas download so OpenRefine can open it.

OpenRefine needs StateAndCountyData.csv on its own, not the zip, so this pulls
it out into data/raw/fea_county_2025/. The zip stays the copy we checksum.

Input:  data/raw/fea_county_2025.zip  (from scripts/acquire_fea.py)
Output: data/raw/fea_county_2025/StateAndCountyData.csv (plus VariableList.csv and the ReadMe)

Run from the repository root:  python scripts/extract_fea.py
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
