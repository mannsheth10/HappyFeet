"""Regression models for RQ2: does low food access still matter once income and
poverty are taken into account?

For each outcome (obesity, diabetes):
    Model 1: outcome ~ low_access
    Model 2: outcome ~ low_access + median_income + poverty_rate

Median income is divided by 10,000 so its coefficient reads as "per $10k".
Both models for an outcome use the same counties, so the low-access coefficient
can be compared between them.

Input:  data/processed/merged_county.csv  (made by scripts/integrate.py)
Output: results/regression_obesity.txt    full model summaries
        results/regression_diabetes.txt
        results/regression_summary.csv    low-access coefficient, p-value and R^2 per model

Run from the repository root:  python scripts/analyze_regression.py
"""
from pathlib import Path

import pandas as pd
import statsmodels.formula.api as smf

ROOT = Path(__file__).resolve().parent.parent
MERGED = ROOT / "data" / "processed" / "merged_county.csv"
RESULTS = ROOT / "results"

COLUMNS = {
    "places_obesity_pct": "obesity",
    "places_diabetes_pct": "diabetes",
    "fea_pct_low_access_2019": "low_access",
    "acs_median_household_income": "median_income",
    "acs_poverty_rate_pct": "poverty_rate",
}


def main() -> None:
    RESULTS.mkdir(exist_ok=True)

    df = pd.read_csv(MERGED, dtype={"fips": str})
    df = df[list(COLUMNS)].rename(columns=COLUMNS)
    df["median_income"] = df["median_income"] / 10_000  # dollars -> $10k

    rows = []
    for outcome in ["obesity", "diabetes"]:
        # Same counties for both models.
        sample = df[[outcome, "low_access", "median_income", "poverty_rate"]].dropna()

        models = {
            "Model 1": f"{outcome} ~ low_access",
            "Model 2": f"{outcome} ~ low_access + median_income + poverty_rate",
        }
        text = []
        for name, formula in models.items():
            result = smf.ols(formula, data=sample).fit()
            text.append(f"{name}: {formula}\n{result.summary()}\n\n")
            rows.append({
                "outcome": outcome,
                "model": name,
                "formula": formula,
                "n_counties": int(result.nobs),
                "low_access_coef": round(result.params["low_access"], 4),
                "low_access_p_value": round(result.pvalues["low_access"], 4),
                "r_squared": round(result.rsquared, 4),
            })

        (RESULTS / f"regression_{outcome}.txt").write_text("".join(text), encoding="utf-8")

    summary = pd.DataFrame(rows)
    summary.to_csv(RESULTS / "regression_summary.csv", index=False)
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
