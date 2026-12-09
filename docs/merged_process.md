# Data Integration Process

After cleaning, we merged the three dataset utilizing our merge script that can be found [here](../scripts/integrate.py), which joins each observation on the five-digit county FIPS code. The script first loads each cleaned file with FIPS read as text, so leading zeros are preserved. It then checks that every FIPS code is five digits and unique. Before merging, it also records which counties would be lost in an inner join and why, saving them [here](../data/processed/merge_unmatched.csv)

To avoid column name collisions, the Census columns were given an acs_  prefix, which is unique from the other prefixes used. The three datasets were then combined with inner joins, each validated as one-to-one, so every county appears exactly once and no records are duplicated. The state and county names were consolidated into one label, and the redundant name columns were dropped.

The resulting file, which can be found [here](../data/processed/merged_county.csv), contains 3,134 counties found in all three datasets. Row counts, column counts, and remaining missing values are saved [here](../data/processed/merge_summary.json). All of these actions together take in 3 separate datasets, merge them together and result in one singular merged dataset. This is the dataset we will then use for analysis. 
