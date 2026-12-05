# Data Dictionary: `merged_county.csv`

Variables in the final integrated dataset, [`data/processed/merged_county.csv`](../data/processed/merged_county.csv) (3,134 counties, 27 variables).

## Variables

| Variable | Definition | Units | Allowed values | Missing (of 3,134) |
|---|---|---|---|---|
| `fips` | County FIPS code: 2-digit state code followed by 3-digit county code. Unique for each row and used to join the three sources. | none | 5-digit text with leading zeros (e.g. `01001`) | 0 |
| `state_abbr` | State postal abbreviation | none | 2 capital letters; 49 states and DC (Connecticut excluded) | 0 |
| `county_name` | County name | none | Text (e.g. `Autauga`) | 0 |
| `places_population` | Total county population, as reported by CDC PLACES (2025 release) | people | Integer ≥ 0 | 0 |
| `places_population_18plus` | County population aged 18 and older, as reported by CDC PLACES (2025 release) | people | Integer ≥ 0 | 0 |
| `places_obesity_pct` | Age-adjusted prevalence of obesity among adults, 2023 (CDC PLACES) | percent | 0–100 | 187 |
| `places_obesity_ci_high` | Upper bound of the 95% CI for `places_obesity_pct` | percent | 0–100 | 187 |
| `places_obesity_ci_low` | Lower bound of the 95% CI for `places_obesity_pct` | percent | 0–100 | 187 |
| `places_food_insecurity_pct` | Age-adjusted prevalence of food insecurity among adults, 2023 (CDC PLACES) | percent | 0–100 | 844 |
| `places_food_insecurity_ci_high` | Upper bound of the 95% CI for `places_food_insecurity_pct` | percent | 0–100 | 844 |
| `places_food_insecurity_ci_low` | Lower bound of the 95% CI for `places_food_insecurity_pct` | percent | 0–100 | 844 |
| `places_diabetes_pct` | Age-adjusted prevalence of diagnosed diabetes among adults, 2023 (CDC PLACES) | percent | 0–100 | 187 |
| `places_diabetes_ci_high` | Upper bound of the 95% CI for `places_diabetes_pct` | percent | 0–100 | 187 |
| `places_diabetes_ci_low` | Lower bound of the 95% CI for `places_diabetes_pct` | percent | 0–100 | 187 |
| `fea_pct_low_access_2019` | Share of the county population living more than 1 mile (urban) or 10 miles (rural) from a supermarket or large grocery store, 2019 (FEA) | percent | 0–100 | 2 |
| `fea_pct_low_access_lowinc_2019` | Share of the county population that is low income and has low access to a store, 2019 (FEA) | percent | 0–100 | 2 |
| `fea_pct_low_access_no_car_2019` | Share of housing units without a car and more than 1 mile from a store, 2019 (FEA) | percent | 0–100 | 2 |
| `fea_pct_low_access_children_2019` | Share of children (under 18) living more than 1 mile from a store, 2019 (FEA) | percent | 0–100 | 5 |
| `fea_pct_low_access_seniors_2019` | Share of seniors (65 and older) living more than 1 mile from a store, 2019 (FEA) | percent | 0–100 | 4 |
| `fea_grocery_per_1k_2020` | Number of grocery stores per 1,000 county residents, 2020 (FEA) | stores per 1,000 residents | Decimal ≥ 0 | 908 |
| `fea_diabetes_pct_2019` | Adult diabetes rate, 2019 (FEA) | percent | 0–100 | 23 |
| `acs_state_name` | State name (ACS) | none | Lowercase text (e.g. `alabama`) | 0 |
| `acs_population` | Total population, 2020–2024 (ACS table B01003) | people | Integer ≥ 0 | 0 |
| `acs_median_household_income` | Median household income, 2020–2024 (ACS table B19013) | US dollars, 2024 inflation-adjusted | Number ≥ 0 | 1 |
| `acs_poverty_universe` | Number of people for whom poverty status is determined, 2020–2024 (ACS table B17001) | people | Integer ≥ 0 | 0 |
| `acs_below_poverty` | Number of people with income below the poverty level, 2020–2024 (ACS table B17001) | people | Integer ≥ 0, no greater than `acs_poverty_universe` | 0 |
| `acs_poverty_rate_pct` | Poverty rate: `acs_below_poverty / acs_poverty_universe × 100`, rounded to 2 decimals | percent | 0–100 | 0 |

## Codes and abbreviations

| Code | Meaning |
|---|---|
| FIPS | Federal Information Processing Standards code identifying a U.S. county |
| PLACES | CDC "PLACES: Local Data for Better Health" model-based health estimates |
| FEA | USDA Economic Research Service Food Environment Atlas |
| ACS | U.S. Census Bureau American Community Survey 5-year estimates |
| CI | Confidence interval (95%) |
| `_pct` | Variable is a percentage on a 0–100 scale (e.g. 31.2 means 31.2%) |
| `_2019`, `_2020` | Year the FEA data describe |
| `places_`, `fea_`, `acs_` | Source dataset of the variable |

## Missing values

Missing values are represented by **blank cells**. The placeholder codes used in the original sources (`-9999` and `-8888` in the FEA, `-666666666` in the ACS) were replaced with blank cells during cleaning, so no placeholder codes remain in the file.