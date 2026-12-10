# Does Food Access Predict Health Outcomes? 

## Contributors

- Jacob Drucker 

- Vansh Patel

- Mann Sheth

- Shuvam Sinha

## Summary
For this project we want to look at whether where people live has anything to do with how healthy they are. More specifically, we're trying to see if counties where a lot of people live far from a grocery store also have higher adult obesity and diabetes rates, and if that holds up once income and poverty are taken into account. People assume bad food access and poor health go together, so we wanted to actually test it. 

In our project, we wanted to determine whether the location of people and where they live has an effect on their health. We wanted to see if counties with less access to grocery stores observe a higher adult obesity and diabetes rate while taking into account income levels. We were interested in analyzing if less access to food leads to poor health for people in those counties. In our project, we utilized 3 different datasets and combined them all together for analysis. The first dataset is a U.S Census dataset (Raw data can be found [here](data/raw/acs5_county_2024.csv)) providing income levels on a per county basis allowing us access to wealth and poverty levels inside each county. The next dataset is from the USDA Food Environment Atlas (raw data can be found [here](data/raw/fea_county_2025.zip)) and provides information on access to food and grocery stores on a per county basis. The final dataset is from the CDC (raw data can be found [here](data/raw/places_county_2025.csv)) and provides information on obesity and diabetes rates also on a per county basis. All 3 of these datasets were merged together using the Federal Information Processing Standards (FIPS) code for each county with each county having its own unique code that could be used to match records across different datasets. 

Our motivation for this project mainly came from when we were brainstorming as a group and someone brought up how there are not too many grocery stores directly on campus. After hearing this, someone thought of the idea of analyzing access to grocery stores and how that affects the health of those individuals. From a simple comment about campus grocery stores, we decided to extrapolate to the entire country and determine how access to grocery stores in a given county may affect the health of the individuals in those counties. 

Our research question is among US counties is the share of residents with low access to grocery stores associated with higher adult obesity and diabetes, after adjusting for poverty rates and median household income. We then broke this research question down into 4 parts. 1. How strong is the link between the share of a county's population with low food access and its obesity and diabetes rates on their own, before we add in any other variables? 2. Once median household income and the poverty rates are added, does food access still matter or does most of the effect turn out to really be about income? And does poor food access hurt more in low income counties than in wealthier ones? 3. Which groups matter the most? The USDA data breaks low access down for low income residents, households without a car, kids and seniors, so which of these lines up most with health outcomes? PLACES also has a self reported food insecurity measure, so is living far from a store or not being able to afford food the bigger factor? 4. Where are the counties that have all three problems at once, meaning low food access, high poverty and high obesity, and do they cluster in certain states or regions? 

To summarize our findings, we concluded that distance to a grocery store alone is not a predictor of obesity and diabetes at the county level. The strongest correlation was found when income and poverty were included as variables as well as when it was combined with low income or lack of access to a car. This indicates that low access alone is not the best indicator of diabetes or obesity however there is a moderate correlation when adding income values and access to a car.


## Data Profile
### US Census Bureau 

Raw data: [ACS Raw Data](data/raw/acs5_county_2024.csv)

The structure of this dataset is a CSV with 3,222 rows and 7 different columns and was pulled from the US Census Bureau using an API key. Each row is a different observation with each observation being a unique county in the United States. Included in the columns is both a state and county code which can be combined together to create a FIPS code, which as mentioned before is how we will integrate all of the datasets and is a unique identifier for each county. The content of this dataset consists of economic values for every county in the US. It gives us an overall metric to evaluate economic income and standing in a particular county and a mode of comparing counties across the country. Some characteristics of this dataset entail its ability to separate out people who have an income below the poverty line as well as people who are considered in poverty status. One ethical constraint present in this dataset is the idea that some counties have both extremely wealthy and extremely poor areas. This wealth distribution in some counties can create fallacies and the ethics of classifying counties as more well off than they actually are could create dangers when trying to use this information in the real world. For example, a county like Cook with a city as large as Chicago with parts of the city being extremely wealthy while other parts of it are some of the poorest can create ethical concerns when looking at this data on a per county basis. This dataset relates to our question as it gives us an economic measure on a per county basis allowing us to hold income and poverty levels constant when looking into if health is affected by the access, or lack thereof, of grocery stores. 

### US Department of Agriculture (Food Atlas)

Raw Data: [FEA Raw Data](data/raw/fea_county_2025.zip)

The raw data is a zip file containing StateAndCountyData.csv, a long-format file with one row per county per variable: 957,753 rows covering about 300 food environment indicators. After cleaning, the dataset ([FEA Clean Data](data/processed/fea_clean.csv)) has 3,136 rows, one per county, and 10 columns. It includes a five-digit FIPS code for each county, which allows us to match records across datasets. In terms of the content of this dataset, it gives us information on the level of access to a food store in different counties. For each county, it provides us an aggregated percentage of people who have low access to food giving us a baseline as to the ability of individuals to have access to food stores. In addition to an aggregated value, it also provides us the percentage of people who have access to food stores separated by different groups. Some of these different groups include people with no cars, senior citizens and children. With the information on accessibility to food stores, it also provides information as to the percentage of people with diabetes on a per county basis. One ethical constraint in this dataset is how low access to food stores is determined. In the Atlas definition of low access, it determined that low access is being over 1 mile away in an urban area or 10 miles away in a rural area. This is a value that is relatively arbitrary and changes based on where you are located. So some people may be determined as being within range of a grocery store when they are actually not and vice versa. This can cause some counties to have misleading values and can create ethical problems when comparing between counties. This dataset relates to our research question as it provides us metrics that can be used to determine access to grocery stores. By having this information, we can use it to determine if there is a correlation between access to food stores and health in a given population. 

### Center For Disease Control and Prevention (PLACES County Data)

Raw Data: [PLACES Raw Data](data/raw/places_county_2025.csv)

The last dataset we utilized was the PLACES dataset which gave us information pertaining to the health of individuals in a given county. In this dataset, it is presented as a CSV and there are 14 different columns and 3,143 different observations. One of these columns is again the FIPS code allowing us to combine the observations together from different datasets. Within the data, it provides us information on the county population as well as the population of those 18 plus. From there, it gives us health information of the population in those counties. Some of these health observations include the percentage of people with obesity, food insecurity, and diabetes. This is then also presented with the lower and upper confidence intervals for each grouping. These data points allow us to make an assessment of the health of the county as a whole and can help us determine whether things like obesity and diabetes are prevalent in the area. One ethical constraint of this is that some counties may be misrepresented as a determining factor of these numbers is the ability of the people in the county to have access to a medical facility to be diagnosed with something like diabetes or obesity. Because access to medical facilities is different for each county, some counties may be misrepresented and not accurate which can lead to ethical issues if the results are used in practice. One legal constraint of this data surrounds around the idea that because this data contains health information, when acquiring this information, it must follow all HIPAA rules and regulations and no person level information could be presented. This leads to a constraint as for future work, if more detailed analysis was needed, no additional data would be able to be provided due to HIPAA laws. This data relates to our research question as it gives us the information we need to assess the actual health of people in the county and determine if obesity and diabetes are prevalent in these areas so we can then use that information in unison with the other two datasets to answer our research question. 

Data were downloaded and checksummed with [acquire_census.py](scripts/acquire_census.py), [acquire_fea.py](scripts/acquire_fea.py), and [acquire_places.py](scripts/acquire_places.py). Download details and SHA-256 checksums are in [data/raw](data/raw).

### Licenses, Terms of Use, and Documentation

The USDA Food Environment Atlas and CDC PLACES data are in the U.S. public domain. The Census data were obtained through the Census Bureau Data API under its [Terms of Service](https://www.census.gov/data/developers/terms-of-service.html). **This product uses the Census Bureau Data API but is not endorsed or certified by the Census Bureau.**

- Data license (CC BY 4.0) and source terms: [DATA_LICENSE.md](DATA_LICENSE.md)
- Code license (MIT): [LICENSE](LICENSE)
- Data dictionary: [docs/data_dictionary.md](docs/data_dictionary.md)
- Machine-readable metadata (DCAT): [metadata.json](metadata.json)

## Data Quality Assessment Summary

Before analysis, we assessed each of our three county-level datasets on four dimensions of data quality: completeness, consistency, accuracy, and timeliness. A summary of our analysis can be found below. 

For review, our in depth analysis of the completeness, consistency, accuracy, and timeliness can be found below:

US Census Bureau County Income (ACS): [ACS Quality Assessment](docs/census_quality_pre.md)

Food Atlas (FEA): [FEA Quality Assessment](docs/fea_quality_pre.md)

PLACES (CDC): [PLACES Quality Assessment](docs/places_quality_pre.md)

### Completeness
The ACS data are nearly complete. All 50 states, the District of Columbia, and Puerto Rico are represented, and the row count matches the total from the source. The only missing value is the median household income for De Baca County, New Mexico, which was recorded as the placeholder -666666666 instead of a real number.

The FEA file has complete identifiers (FIPS, state, and county name) but gaps in its measures. Overall, low-income, and no-car low access each have 3 missing values, children have 6, seniors have 5, and diabetes has 24. Grocery stores per 1,000 residents have 910, by far the largest gap. The Atlas originally coded these gaps as -9999 or -8888, and we replaced them with blank cells.

PLACES have complete identifiers and population counts. However, 187 counties are missing adjusted obesity and diabetes estimates, and 844 are missing adjusted food insecurity estimates recorded as null. 

### Consistency

In all three datasets, FIPS codes are five digits, unique, and usable as the unique identifier. In the ACS file, the code is built from a two-digit state code and a three-digit county code. All numeric columns follow the same schema (no negative values expected), except for the placeholder income value. Text columns contain only text, and all state names are valid.

The main consistency problem is Connecticut. The Atlas uses the old county codes (09001–09015), while ACS and PLACES use the newer planning-region codes (09110–09190). The two differing codes cannot be joined, so we removed these rows and recorded them in [fea_excluded.csv](data/processed/fea_excluded.csv). That leaves 50 Atlas states (49 states plus Washington D.C.).

We also removed the Atlas' adult obesity column because it reports one state-level value repeated across every county in a state. PLACES will supply obesity, and we will cross-check it against diabetes. PLACES has 51 entries (50 states plus D.C.) and uses the updated relevant FIPS codes.

### Accuracy

We had no independent source against which to verify semantic accuracy, so we relied on syntactic and logic tests. In the ACS file, names are valid text and populations range from 33 to about 9.9 million. Logic tests confirmed that no counts were negative, that no county had more people below the poverty line than residents, and that no income exceeded $250,000. The only failure was the placeholder income value.

In the Atlas, every column parses as a number, all percentages fall between 0 and 100, and grocery stores per 1,000 residents range from 0.04 to 2.34, which makes sense in this situation. One issue is that the overall measure used to determine access to a grocery stores uses one mile in urban areas and ten miles in rural areas, while the children, seniors, and no-car measures use one mile everywhere. This explains why Holmes County, Ohio has 5% overall low access but 89% for children, and why Kusilvak, Alaska shows 0% overall but 55% for no-car households. These columns shouldn't be compared directly with the overall measure in rural counties.

PLACES values are numeric and plausible. Adjusted obesity ranges from 17% to 55%, diabetes from 6% to 24%, and food insecurity from 5% to 47%.

### Timeliness

The ACS data were released in January 2026 and cover a five-year period ending in 2024. The Atlas data was released in 2025, but its low-access and diabetes data are from 2019 and its grocery store data from 2020. Timeliness details for the Atlas and PLACES are recorded in their manifest files which can be found in [data/raw](data/raw). The mismatch in time periods is a limitation to acknowledge in the analysis but is recent and similair enough for us to continue our analysis. 

### Conclusion

The three datasets are clean enough to merge on the FIPS code and will be sufficient for data analysis and to answer our research question. The main limitations are the large amount of missing grocery store data, Connecticut's exclusion from the Atlas merge, the mixed distance definitions in the Atlas, and the gap between the 2019–2020 Atlas data and the more recent ACS and PLACES data. Overall, the data is suitable for our analysis for this project but these limitations must be noted if results are to be used in practice. 

## Data Cleaning

Once acquiring our raw data and taking into account our data quality assessment, we began cleaning our dataset utilizing Open Refine. 

### USDA Food Environment Atlas

The cleaned dataset can be found here: [FEA Clean Data](data/processed/fea_clean.csv)

The full Open Refine data cleaning JSON recipe can be found here: [Atlas Recipe](data/openrefine_history/fea_operations.json)

The first step in our data cleaning was to remove variables that would not help us answer our research question. We kept eight: the five low-access measures, grocery stores per 1,000 residents, diabetes percentage, and obesity percentage. This limits our analysis to relevant data and gives every county the same set of measures, which improves consistency across the three datasets. It also supports accuracy by leaving out measures that do not suit a county-level analysis.

Next, we pivoted the data with OpenRefine's key-value columnize feature. The raw file is in a long format, with one row per county per variable (957,753 rows), so this step turned each variable into its own column and each county into a single row. This puts the Atlas in the same one-row-per-county layout as the other two datasets, which the merge requires.

We then removed the adult obesity column. It had only 46 distinct values across 3,144 counties because it is a state-level estimate repeated for every county in a state, so keeping it would misrepresent county-level differences. PLACES supplies county-level obesity instead.

We then converted the Atlas' missing-data codes (-9999 and -8888) to blank cells and stored the values as numbers. The codes are not real measurements, so leaving them in would distort our analysis. Removing them improves accuracy. The blank cells improve completeness by showing exactly which values are missing so missing data can be reported and handled properly. Storing the values as numbers also keeps each column's format consistent.

Finally, we removed Connecticut's rows because the Atlas uses the old county codes, which do not match the planning-region codes in the other two datasets. Removing them resolves this consistency problem and prevents failed or incorrect merges, which improves accuracy. It does reduce completeness, since Connecticut is no longer represented, so we recorded the excluded rows separately. We thought that the gain in accuracy outweighed the loss in completeness.

Overall, these steps produced a focused, consistently formatted food access dataset that is ready to merge and no longer contains placeholder values. They address consistency, accuracy, and completeness of our dataset allowing for more reliable analysis. 


### PLACES Health Data 

The cleaned dataset can be found here: [PLACES Clean Data](data/processed/places_county_2025_clean.csv)

The full Open Refine data cleaning JSON recipe can be found here: [PLACES Recipe](data/openrefine_history/places_operations.json)

The first step in our PLACES data cleaning was to remove unneeded variables. We reordered the columns and kept eleven: the county FIPS code, state, county name, total population, adult population, and the adjusted prevalence and 95% confidence interval for obesity, food insecurity, and diabetes. This limits our analysis to relevant data and keeps the dataset aligned with the other two, which improves consistency. It also supports accuracy by leaving out measures that do not fit our analysis.

Next, we split each confidence interval into lower and upper columns. We removed the parentheses and spaces, split the text at the comma, converted each half to a number, and removed the original columns to get these values. This improves consistency, because every column now holds one value in one format.

Finally, we renamed the columns to match our naming scheme. The county code column became "fips" to match the merge key, and a "places_" prefix prevents name collisions when the datasets are combined. We also corrected the obesity confidence interval labels, where the lower and upper bounds had initially been given each other's names. This improves consistency through clear, predictable names, and it improves accuracy by labeling each bound correctly.

Overall, these steps produced a numeric, consistently labeled PLACES dataset that is ready to merge and analyze. Cleaning improved consistency and accuracy so it can be ready for analysis. 

### County Income and Poverty Data

The cleaned dataset can be found here: [County Income Clean Data](data/processed/county_income_2024_cleaned.csv)

The full Open Refine data cleaning JSON recipe can be found here: [County Income Recipe](data/openrefine_history/county_income_operations)

The first step in our ACS data cleaning was to split the combined name column at the comma into county_name and state_name. This allows us to filter, group, and compare by county or by state. It improves consistency, because each column now holds one kind of information in one format.

Then, we renamed the columns from Census variable codes to more descriptive names. This improves consistency by making every column understandable during analysis. We also converted the population, income, and poverty columns from text to numbers so they can be used in calculations.

Our next step was to create the FIPS code by attaching the county code to the state code and moving the new column to the front of the dataset. This gives each county a unique identifier in the same five-digit format used by the other two datasets which improves consistency so the merge can be effective.

After that, we removed the Puerto Rico rows. The Atlas and PLACES datasets cover only the 50 states and the District of Columbia, so Puerto Rico would have no match. Removing it aligns the three datasets and prevents unmatched records from entering the merge, which improves consistency and accuracy. It slightly reduces completeness, but we felt that matching the geographic coverage was more important.

Finally, we standardized the text in the name columns by converting them to lowercase, replacing spaces in county names with underscores, and removing the leading space left in the state name by the split. This removes hidden characters that could cause mismatches, which improves consistency and accuracy.

Overall, these steps produced a consistently formatted ACS dataset with descriptive column names and a reliable FIPS key, ready to merge with the other two. Cleaning improved consistency and accuracy at a small cost to completeness. 

### Integrating Data 

Once we fully cleaned our data, we created a merge script that merged each dataset into one. We did this by merging it on the FIPS code that uniquely identifies each county allowing us to be confident that record linkage was accurate and conducted correctly. The script for record linkage can be found here: [Integration Script](scripts/integrate.py) and a description of our integration process can be found [here](docs/merged_process.md)

The merged dataset can be found here: [Merged Data](data/processed/merged_county.csv). Counties not present in all three sources are listed in [merge_unmatched.csv](data/processed/merge_unmatched.csv), and row and missing-value counts are in [merge_summary.json](data/processed/merge_summary.json).

## Findings

In conducting analysis to answer our 4 main questions originally found in our project plan [Project Plan](ProjectPlan.md), we found many differing results. To start, overall low access to grocery stores without considering income was not meaningfully correlated with diabetes or obesity. We found that diabetes has only a -0.07 R value and obesity only presents a -0.06 R value. Alongside this, as seen below, the trend line in the access-obesity scatterplot is nearly flat and slopes slightly downward: obesity changes by only −0.014 points for each 1-point increase in low access. On its own, low access explains about 0.3% of the variation in each outcome (R² = 0.003). Given these values, the correlation is negligible meaning there is not a high correlation between low access with diabetes and obesity. 

![Low-Access to Obesity](results/fig_low_access_vs_health.png)

Moving to our next question about whether adding income changes our findings from the first question, we found that adding median household income and poverty rate raises R² to 0.414 for obesity and 0.659 for diabetes. For diabetes, the low-access coefficient shrinks from −0.0062 to −0.0012 and is no longer statistically significant (p = 0.374). For obesity, it stays slightly negative (−0.0108), so 10 more points of low access goes with about 0.1 points less obesity. Given this data, we can conclude that income matters far more compared to the average as each additional $10,000 of median income is associated with 1.45 points less obesity.

When determining which groups matter the most, we found that households with no car and low access show the strongest link of any access group, with correlations of 0.29 for obesity and 0.44 for diabetes. Children (0.22), seniors (0.22), and low-income residents (0.15) also correlate with obesity more strongly than overall low access does. We then see that food insecurity has the highest correlations (0.57 with obesity and 0.94 with diabetes). Given these results, we see that variables like access to a car, and food insecurity correlate much more with diabetes and obesity than the overall average. 

Looking at some of the most affected counties, we see that 87 counties are in the top 25% for low access (≥32.8%), poverty (≥17.3%), and obesity (≥40.6%) simultaneously, nearly double the roughly 47 expected if the conditions were unrelated. These counties are concentrated in the South, which has 66 of the 87 (76%) but only 44% of the counties analyzed. Louisiana has the most (12), followed by Georgia and Texas (8 each) and Alabama, Mississippi, and South Dakota (7 each). Alabama's Black Belt has the most severe cases, such as Perry County (54.0% obesity, 31.4% poverty) and Greene County (53.4% and 40.1%). These provide some indication as to specific regions with these problems arising and can be used for further research to find indications of the reason why. 

Overall, from our analysis we can conclude that distance to a grocery store alone doesn't predict obesity or diabetes at the county level. Income and poverty are the strongest correlates, and access is associated with poorer health mainly when combined with low income or mobility. These patterns suggest that affordability and transportation may deserve as much attention as store locations.

All scripts used for analysis can be found here: 

[Correlation Script](scripts/analyze_correlations.py)

[Regression Script](scripts/analyze_regression.py)

Scripts used to create figures can be found here:

[Figure Script](scripts/make_figures.py)

## Lessons Learned and Future Work

During our project, one of the main lessons we learned was the importance of understanding the inner workings and the structure of the data. Outside of this class, we have never worked with multiple datasets to answer one question and never had to acquire, clean and merge our data in this form before. So when first coming to an agreement to answer this research question and use these datasets, we were unsure of how we would accomplish our goal and the steps we would have to take. When first starting, we jumped straight into creating scripts for data acquisition and trying to clean our data so we can immediately get it merged. While there was some benefit to this, I think one of the biggest lessons we learned was the importance of taking a step back and actually understanding the data, how it is presented and what is needed to be done before it can actually be useful. If we took some time to really understand how things like FIPS codes are created and presented, what blank data points or large outliers actually mean, or just understanding how the three datasets relate to each other, I think we would have saved ourselves some time and gotten a deeper understanding of the data and the project steps much earlier in the process. We learned that this analysis earlier on in the process allows a much more holistic understanding of the project, research question, datasets, and process as a whole. One other lesson we learned was what it entails to actually go through a project from start to finish. For most of us, this was our first time having to come up with our own research question, find data to match that research question and be able to find a way to integrate the data together so we can do our analysis. So I think this project taught us lessons about brainstorming, data discovery and acquisition, and full project management. 

Some potential future work that we thought about as we navigated this project was expanding the project to include what types of food people eat in different areas and how that relates to obesity and diabetes. We found that access to grocery stores has a moderate affect on diabetes and obesity especially when income and access to a car is added to the correlation so we would then want to dive deeper and analyze what they are actually eating and are there any commonalities between people with low access and their diets. This could be interesting to see as we know that low access, income, and lack of access to a car correlates to higher diabetes and obesity rates, but what is truly causing that. Could it be that they are not getting enough of one food group like fruits and vegetables or are they eating too many high fat content foods? Diving deeper into this question allows us to get a more holistic answer to our research question and gives us more information on the root problem so if this project is ever used in practice, you would have the whole story. One other potential future project that could stem from this is analyzing what types of stores these people shop at if they have low access to food. Are they shopping at the local gas station because the nearest grocery store is too far, are they travelling long distances to go to a grocery store or are they utilizing some other service. This question helps us get a better understanding of what is actually happening and what a livelihood of someone without access to a grocery store may look like. Then if this information was used in practice, you would be able to get more of the story and see what the landscape actually looks like so you know what steps would need to be taken to solve the root problem of the issue. 

## Challenges

One of the biggest challenges we faced was matching all of the counties together between datasets using the FIPS code when not all of them had the same form. The biggest challenge arose when we discovered that the counties in Connecticut specifically in the Food Atlas dataset utilized old codes that would not match with the other two datasets. This meant that record linkage and merging the datasets specifically for Connecticut would be extremely difficult and potentially not as accurate. We considered utilizing the county names to merge these points with the other datasets but discovered that some counties share the same name with other counties but are not the actual same place. This would cause potentially fictitious links and could skew our results if we linked certain counties incorrectly. Because of this, to preserve accuracy, we excluded these counties from our full analysis and added them to [FEA Excluded](data/processed/fea_excluded.csv). While this decreased completeness, to ensure we got accurate and reliable data and results, we thought this was the best method to solve this issue. Another challenge that we faced was managing to stay organized in the Github repository with as large of a project as this. Early on, we did not establish an organization method that made sense for all of us and allowed us to stay organized. Because of this, files were often placed in different locations and navigating the repository was often difficult. Once we noted this, as a group, we quickly established a method to keep track of all of our files and make an organization that made sense for all of us. Once we did this, it was a lot easier to navigate our repository and finding files and knowing where to place files was much easier. This was one of the most influential changes we made as a group as because the project itself was very long and required a lot of information, an organized repository made us much more efficient and ensured all group members were on the same page. One last challenge we faced was navigating how we wanted to format our datasets to ensure they all followed the same format before merging. All of the datasets followed a different format with some showing blank values a certain way, some addressing columns a certain way and many other data format choices that were different from each other. Because of this, we needed to establish a global format rule that we would all follow when cleaning our dataset. This was something we did not note early on and caused data to be formatted differently even after initial cleaning. Once we noted this, we created a global formatting rule which established rules as to how we wanted to handle certain format decisions and what format all of the data should follow. This resolution allowed all of our data to be formatted correctly and allowed merging the datasets to result in a consistent and global format so analysis can be conducted on all of the datasets at the same time. Overall, we faced many challenges over the course of this project but these were some of the most influential problems and where we learned our biggest lessons. With this project, we hope to continue to grow our data science skills and utilize these lessons in following projects to improve our overall project development. 

## Contribution Breakdown

### Mann Sheth
The contribution report for everything up to milestone 3 can be found [here](cont_files/Mann_Sheth_StatusReport_Contribution.md). For the final phase of our project, I was tasked with taking the merged dataset created by Vansh and using it to answer the 4 main questions we outlined in the Project Plan. I created the scripts for data analysis and data visualization. For the final phase of our project, I was tasked with taking the merged dataset created by Vansh and using it to solve our 4 main questions that we outlined in the Project Plan. I created the scripts for data analysis as well as data visualization (correlation and regression plots). I ensured that these scripts would be reproducible so they run as steps in the workflow with no manual edits.

### Jacob Drucker 

The contribution report for everything up to milestone 3 can be found [here](cont_files/Jacob_Drucker_StatusReport_Contribution.md).For the final part of our project, I was tasked with creating the README based off of everything we have done to this point as well as the new information my group members found. I compiled all of the information from past milestones, answered all README questions outlined in the project description based on our data acquisition and analysis and linked all necessary files to the README. Overall, my task was to document all parts of the project and answer the imperative questions surrounding data acquisition, data quality, data cleaning, findings, future work and challenges bringing together our final report that can be found in the README.

### Vansh Patel
My contribution report for everything up to milestone 3 can be found [here](cont_files/Vansh_Patel_StatusReport_Contribution.md). Before this milestone I merged the three cleaned datasets with the integration script and did the first exploratory analysis. For the final part my job was the workflow and reproducibility. I wrote the [Snakefile](Snakefile) that connects all of our scripts and I added [verify_raw.py](scripts/verify_raw.py), [extract_fea.py](scripts/extract_fea.py) and [check_cleaned.py](scripts/check_cleaned.py) so the checksums get checked and the OpenRefine step fits in with everything else. When I was testing I noticed the Census checksum didn't match anymore because the file was first saved on Windows and git changed its line endings, so my checksum script checks for that. After that I tested everything from a fresh clone, saved our pip freeze and wrote the Reproducing section.

### Shuvam Sinha
My contribution report for everything up to milestone 3 can be found [here](cont_files/Shuvam_Sinha_StatusReport_Contribution.md). For that milestone I took care of the USDA Food Environment Atlas from start to finish, which included the acquisition script, the quality assessment, and the cleaning in OpenRefine. In the final part I was responsible for metadata and documentation. I wrote the DCAT metadata in [metadata.json](metadata.json) and the [data dictionary](docs/data_dictionary.md) for our merged dataset. I also added the code [LICENSE](LICENSE), [DATA_LICENSE.md](DATA_LICENSE.md), which covers our data and the terms for each source, and the [references](docs/references.md). On top of that, I fixed links and made edits throughout the README.

## Reproducing

Everything you need to rerun our project is already in this repo. That includes the raw data, the cleaned data and all of the scripts. None of our files are over 50MB so nothing needs to be downloaded from Box. We used Snakemake to tie the scripts together and the steps are in the [Snakefile](Snakefile). Each rule in it just runs one script from the [scripts](scripts) folder, so every step can be run by itself too. Since our cleaning was done in OpenRefine the workflow is split in two parts. The `acquire` part handles everything up to OpenRefine and the `all` part takes the cleaned files and produces the results.

### Repository layout

- [data/raw](data/raw) holds the raw downloads along with a manifest for each one that has the source URL, the download time and a SHA-256 checksum
- [data/openrefine_history](data/openrefine_history) holds the OpenRefine recipe for each dataset
- [data/processed](data/processed) holds the cleaned files, the merged dataset and the records from the merge
- [data/etc](data/etc) is the first copies of the data we uploaded for Milestone 2, the workflow doesn't use them but we kept them as a record
- [scripts](scripts) has one script for each step and each one is named after what it does
- [results](results) has our tables and regression output and [results/figures](results/figures) has the figures used in this report
- [docs](docs) has the quality assessments, the [data dictionary](docs/data_dictionary.md), notes on the merge and our references
- [cont_files](cont_files) has everyone's contribution summaries from the earlier milestones

The file names say what the data is and what year it's from. In the cleaned files every column starts with the source it came from, so `places_`, `fea_` or `acs_`, which keeps the names from colliding after the merge.

### 1. Set up Python

We ran everything on Python 3.12. From the main folder of the repo run:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

If you are on Windows the activate command is `.venv\Scripts\activate` instead. Snakemake gets installed with everything else. [requirements.txt](requirements.txt) lists the packages we installed and [requirements-freeze.txt](requirements-freeze.txt) is the output of `pip freeze` with the exact version of every package we had.

### 2. Run the acquisition workflow

```bash
snakemake --cores 1 acquire
```

The first three rules are `acquire_census`, `acquire_places` and `acquire_fea`. They run [acquire_census.py](scripts/acquire_census.py), [acquire_places.py](scripts/acquire_places.py) and [acquire_fea.py](scripts/acquire_fea.py). Our raw files are already in [data/raw](data/raw) so Snakemake will skip these, but if you delete a raw file and its manifest the rule will download it again and write a new manifest.

Next `verify_raw` runs [verify_raw.py](scripts/verify_raw.py). It recomputes the SHA-256 checksum for each raw file and compares it to what is saved in [acs5_manifest.json](data/raw/acs5_manifest.json), [places_manifest.json](data/raw/places_manifest.json) and [fea_manifest.json](data/raw/fea_manifest.json). If anything changed the workflow stops. This check happens every time `acquire` is run.

Last is `extract_fea` which runs [extract_fea.py](scripts/extract_fea.py) to unzip the Food Atlas so StateAndCountyData.csv can be opened in OpenRefine.

We tried downloading PLACES and the Food Atlas again from scratch and the checksums were exactly the same as ours. To download the Census data again you need a free API key from https://api.census.gov/data/key_signup.html saved as an environment variable called `CENSUS_API_KEY`. You only need the key for a new download. Checking the file we already have works without it.

### 3. Clean the data in OpenRefine

This is the only step that isn't automated. Our cleaned files are already in [data/processed](data/processed), so if you only want to rerun the analysis you can go straight to step 4. To redo the cleaning follow these steps for each dataset:

1. Make a new OpenRefine project from the raw file. When importing uncheck "Parse cell text into numbers, dates" or else the FIPS codes will lose their leading zeros.
2. Open Undo / Redo, click Apply and paste in that dataset's recipe.
3. Export it as Comma-separated value and save it in [data/processed](data/processed) under the name listed below.

- Census: open [acs5_county_2024.csv](data/raw/acs5_county_2024.csv), apply [county_income_operations](data/openrefine_history/county_income_operations) and save as `county_income_2024_cleaned.csv`
- PLACES: open [places_county_2025.csv](data/raw/places_county_2025.csv), apply [places_operations.json](data/openrefine_history/places_operations.json) and save as `places_county_2025_clean.csv`
- Food Atlas: open `data/raw/fea_county_2025/StateAndCountyData.csv` that step 2 made, apply [fea_operations.json](data/openrefine_history/fea_operations.json) and save as `fea_clean.csv`

### 4. Run the analysis workflow

```bash
snakemake --cores 1 --forceall all
```

Without `--forceall` Snakemake might decide the results in the repo are already up to date and skip them. It won't touch the raw data because this part starts from the cleaned files. The rules run in this order:

1. `check_cleaned` runs [check_cleaned.py](scripts/check_cleaned.py). It makes sure all three cleaned files exist and that every FIPS code is 5 digits and unique, then saves a checksum of each one to [cleaned_manifest.json](data/processed/cleaned_manifest.json). That way we have a record of which cleaned data the results were made from.
2. `integrate` runs [integrate.py](scripts/integrate.py) to merge the datasets on FIPS into [merged_county.csv](data/processed/merged_county.csv)
3. `explore` runs [explore.py](scripts/explore.py) for the descriptive stats, correlations and first figures
4. `analyze_correlations` runs [analyze_correlations.py](scripts/analyze_correlations.py) for the correlation tables and the triple burden counties
5. `analyze_regression` runs [analyze_regression.py](scripts/analyze_regression.py) for the regression models
6. `make_figures` runs [make_figures.py](scripts/make_figures.py) for the figures in our findings

Everything gets saved to [results](results) and [results/figures](results/figures). We tested the whole thing from a fresh clone in a new virtual environment and every csv in results came out exactly the same as the ones in the repo. The figures look the same but the image files aren't byte for byte identical since they were made with different matplotlib versions, and the regression summaries get a new date and time at the top.

## References

### Datasets

Centers for Disease Control and Prevention. (2025). *PLACES: County Data (GIS Friendly Format), 2025 release* [Data set]. https://data.cdc.gov/d/i46a-9kgh

U.S. Census Bureau. (2025). *American Community Survey 5-Year Estimates, 2020–2024* [Data set]. https://api.census.gov/data/2024/acs/acs5

U.S. Department of Agriculture, Economic Research Service. (2025). *Food Environment Atlas* [Data set]. https://www.ers.usda.gov/data-products/food-environment-atlas/data-access-and-documentation-downloads

### Software

Python Software Foundation. *Python* (Version 3.13). https://www.python.org

The pandas development team. *pandas* (Version 2.3.1). https://pandas.pydata.org

Hunter, J. D., & Matplotlib Development Team. *Matplotlib* (Version 3.10.0). https://matplotlib.org

Reitz, K. *Requests* (Version 2.34.2). https://requests.readthedocs.io

OpenRefine contributors. *OpenRefine* (Version 3.10.0). https://openrefine.org

Köster, J., & Snakemake contributors. *Snakemake* (Version 9.21.0). https://snakemake.github.io

