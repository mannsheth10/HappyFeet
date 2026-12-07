"""Descriptive statistics and correlations for the analysis variables (RQ1, RQ3),
plus the counties with low food access, high poverty and high obesity at once (RQ4).

Input:  data/processed/merged_county.csv  (made by scripts/integrate.py)
Output: results/analysis_descriptive_stats.csv
        results/analysis_correlations.csv
        results/triple_burden_counties.csv
        results/triple_burden_by_state.csv

For the statistics and correlations, only counties with no missing values in any
analysis column are used, so every number is based on the same set of counties.
The RQ4 step only requires low access, poverty rate and obesity to be present.

Run from the repository root:  python scripts/analyze_correlations.py
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
MERGED = ROOT / "data" / "processed" / "merged_county.csv"
RESULTS = ROOT / "results"

# Analysis columns, renamed to short names.
COLUMNS = {
    "places_obesity_pct": "obesity",
    "places_diabetes_pct": "diabetes",
    "fea_pct_low_access_2019": "low_access",
    "fea_pct_low_access_lowinc_2019": "low_access_lowinc",
    "fea_pct_low_access_no_car_2019": "low_access_no_car",
    "fea_pct_low_access_children_2019": "low_access_children",
    "fea_pct_low_access_seniors_2019": "low_access_seniors",
    "places_food_insecurity_pct": "food_insecurity",
    "acs_median_household_income": "median_income",
    "acs_poverty_rate_pct": "poverty_rate",
}


def main() -> None:
    RESULTS.mkdir(exist_ok=True)

    df = pd.read_csv(MERGED, dtype={"fips": str})
    df = df[["fips", "state_abbr", "county_name", *COLUMNS]].rename(columns=COLUMNS)

    # Keep only counties with every analysis variable.
    complete = df.dropna()
    print(f"Counties in merged file: {len(df)}")
    print(f"Counties with no missing analysis values: {len(complete)}")

    data = complete[list(COLUMNS.values())]

    # Descriptive statistics.
    stats = data.describe().T
    stats.round(3).to_csv(RESULTS / "analysis_descriptive_stats.csv")
    print("\nDescriptive statistics\n", stats.round(2))

    # Correlation table (Pearson).
    corr = data.corr()
    corr.round(3).to_csv(RESULTS / "analysis_correlations.csv")
    print("\nCorrelations with obesity and diabetes\n", corr[["obesity", "diabetes"]].round(3))

    # RQ4: counties in the top 25% for low access, poverty and obesity.
    # Only these three columns need to be present, so states missing other
    # variables (e.g. food insecurity) are not dropped here.
    q4_cols = ["low_access", "poverty_rate", "obesity"]
    q4 = df.dropna(subset=q4_cols)
    print(f"\nCounties with low access, poverty and obesity data: {len(q4)}")

    limits = {c: q4[c].quantile(0.75) for c in q4_cols}
    burden = q4[
        (q4["low_access"] >= limits["low_access"])
        & (q4["poverty_rate"] >= limits["poverty_rate"])
        & (q4["obesity"] >= limits["obesity"])
    ]
    burden = burden[["fips", "state_abbr", "county_name", *q4_cols]]
    burden = burden.sort_values(["state_abbr", "county_name"])
    burden.to_csv(RESULTS / "triple_burden_counties.csv", index=False)

    by_state = burden["state_abbr"].value_counts().rename_axis("state_abbr").reset_index(name="counties")
    by_state.to_csv(RESULTS / "triple_burden_by_state.csv", index=False)

    print("\nTop 25% cutoffs:", {k: round(float(v), 2) for k, v in limits.items()})
    print(f"Counties in the top 25% for all three: {len(burden)}")
    print(by_state.head(10).to_string(index=False))


if __name__ == "__main__":
    main()
