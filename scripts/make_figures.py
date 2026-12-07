"""Figures for the final report.

1. Scatter plot of low food access (x) against adult obesity (y), with a linear trend
   line from numpy.polyfit. This is the required visualization.
2. Bar chart of the correlation between obesity and each low-access measure.

Input:  data/processed/merged_county.csv  (made by scripts/integrate.py)
Output: results/figures/scatter_access_obesity.png
        results/figures/bar_access_obesity_correlation.png

Run from the repository root:  python scripts/make_figures.py
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
MERGED = ROOT / "data" / "processed" / "merged_county.csv"
FIGURES = ROOT / "results" / "figures"

BLUE = "#257de0"
ORANGE = "#f47230"

ACCESS = {
    "fea_pct_low_access_2019": "All residents",
    "fea_pct_low_access_lowinc_2019": "Low-income residents",
    "fea_pct_low_access_no_car_2019": "Households with no car",
    "fea_pct_low_access_children_2019": "Children",
    "fea_pct_low_access_seniors_2019": "Seniors",
}


def scatter_access_obesity(df: pd.DataFrame) -> None:
    data = df[["fea_pct_low_access_2019", "places_obesity_pct"]].dropna()
    x = data["fea_pct_low_access_2019"]
    y = data["places_obesity_pct"]

    slope, intercept = np.polyfit(x, y, 1)
    r = x.corr(y)
    line_x = np.linspace(x.min(), x.max(), 100)

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.scatter(x, y, s=8, alpha=0.35, color=BLUE, label="County")
    ax.plot(line_x, slope * line_x + intercept, color=ORANGE, linewidth=2,
            label=f"Trend line (slope = {slope:.3f}, r = {r:.2f})")
    ax.set_xlabel("Population with low access to a grocery store (%)")
    ax.set_ylabel("Adult obesity prevalence (%)")
    ax.set_title(f"Low food access vs. adult obesity in U.S. counties (n = {len(data):,})")
    ax.grid(color="#e7e7e7")
    ax.set_axisbelow(True)
    ax.legend(loc="lower right")
    fig.tight_layout()
    fig.savefig(FIGURES / "scatter_access_obesity.png", dpi=150)
    plt.close(fig)


def bar_access_correlation(df: pd.DataFrame) -> None:
    data = df[["places_obesity_pct", *ACCESS]].dropna()
    corr = data.corr()["places_obesity_pct"].drop("places_obesity_pct")
    corr = corr.rename(index=ACCESS).sort_values()

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.barh(corr.index, corr.values, color=BLUE, height=0.6)
    for i, value in enumerate(corr.values):
        ax.annotate(f"{value:.2f}", (value, i), va="center",
                    xytext=(4 if value >= 0 else -4, 0), textcoords="offset points",
                    ha="left" if value >= 0 else "right")
    ax.axvline(0, color="#c2c2c2", linewidth=1)
    ax.set_xlim(min(corr.min(), 0) - 0.08, corr.max() + 0.08)
    ax.set_xlabel("Correlation with adult obesity (Pearson r)")
    ax.set_title(f"Low-access groups vs. adult obesity (n = {len(data):,} counties)")
    ax.grid(axis="x", color="#e7e7e7")
    ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(FIGURES / "bar_access_obesity_correlation.png", dpi=150)
    plt.close(fig)


def main() -> None:
    FIGURES.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(MERGED, dtype={"fips": str})
    scatter_access_obesity(df)
    bar_access_correlation(df)
    print(f"Saved figures to {FIGURES}")


if __name__ == "__main__":
    main()
