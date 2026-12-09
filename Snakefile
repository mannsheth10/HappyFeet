# Snakemake workflow for our project
#
# We cleaned the data in OpenRefine so this is split into two parts.
# snakemake --cores 1 acquire
#     downloads the raw data or checks the copies we have, verifies the checksums
#     and unzips the Food Atlas so it can go into OpenRefine
# after that the raw files get cleaned in OpenRefine with the recipes in data/openrefine_history
# snakemake --cores 1 --forceall all
#     goes from the cleaned files to the final results
#
# Each rule only runs one script from scripts/ so they can also be run one at a time.

PY = "python"

RAW = {
    "census": "data/raw/acs5_county_2024.csv",
    "places": "data/raw/places_county_2025.csv",
    "fea": "data/raw/fea_county_2025.zip",
}
MANIFEST = {
    "census": "data/raw/acs5_manifest.json",
    "places": "data/raw/places_manifest.json",
    "fea": "data/raw/fea_manifest.json",
}
CLEANED = [
    "data/processed/county_income_2024_cleaned.csv",
    "data/processed/fea_clean.csv",
    "data/processed/places_county_2025_clean.csv",
]
MERGED = "data/processed/merged_county.csv"


rule all:
    input:
        "results/descriptive_stats.csv",
        "results/analysis_correlations.csv",
        "results/regression_summary.csv",
        "results/figures/scatter_access_obesity.png",
        "results/figures/bar_access_obesity_correlation.png",


rule acquire:
    input:
        "data/raw/fea_county_2025/StateAndCountyData.csv",
        RAW["census"],
        RAW["places"],
        "logs/raw_checksums.txt",


# part 1, acquisition

rule acquire_census:
    output:
        RAW["census"],
        MANIFEST["census"],
    shell:
        "{PY} scripts/acquire_census.py"


rule acquire_places:
    output:
        RAW["places"],
        MANIFEST["places"],
    shell:
        "{PY} scripts/acquire_places.py"


rule acquire_fea:
    output:
        RAW["fea"],
        MANIFEST["fea"],
    shell:
        "{PY} scripts/acquire_fea.py"


# the output is temp so this check runs again every time acquire is run
rule verify_raw:
    input:
        list(RAW.values()),
        list(MANIFEST.values()),
    output:
        temp("logs/raw_checksums.txt"),
    shell:
        "{PY} scripts/verify_raw.py > {output}"


rule extract_fea:
    input:
        RAW["fea"],
        "logs/raw_checksums.txt",
    output:
        "data/raw/fea_county_2025/StateAndCountyData.csv",
    shell:
        "{PY} scripts/extract_fea.py"


# part 2, analysis. The cleaned files don't have a rule because they come from OpenRefine

rule check_cleaned:
    input:
        CLEANED,
    output:
        "data/processed/cleaned_manifest.json",
    shell:
        "{PY} scripts/check_cleaned.py"


rule integrate:
    input:
        CLEANED,
        "data/processed/cleaned_manifest.json",
    output:
        MERGED,
        "data/processed/merge_unmatched.csv",
        "data/processed/merge_summary.json",
    shell:
        "{PY} scripts/integrate.py"


rule explore:
    input:
        MERGED,
    output:
        "results/descriptive_stats.csv",
        "results/correlations.csv",
        "results/fig_low_access_vs_health.png",
        "results/fig_diabetes_places_vs_fea.png",
        "results/fig_correlation_heatmap.png",
    shell:
        "{PY} scripts/explore.py"


rule analyze_correlations:
    input:
        MERGED,
    output:
        "results/analysis_descriptive_stats.csv",
        "results/analysis_correlations.csv",
        "results/triple_burden_counties.csv",
        "results/triple_burden_by_state.csv",
    shell:
        "{PY} scripts/analyze_correlations.py"


rule analyze_regression:
    input:
        MERGED,
    output:
        "results/regression_obesity.txt",
        "results/regression_diabetes.txt",
        "results/regression_summary.csv",
    shell:
        "{PY} scripts/analyze_regression.py"


rule make_figures:
    input:
        MERGED,
    output:
        "results/figures/scatter_access_obesity.png",
        "results/figures/bar_access_obesity_correlation.png",
    shell:
        "{PY} scripts/make_figures.py"
