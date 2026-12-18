# Customer Recommendation System

<!-- project6-day1 -->
## Project overview
End-to-end top-N product recommendations from implicit retail purchase feedback. This differs from customer segmentation: the goal is to rank unseen in-catalog products with popularity, content-based, collaborative, latent factor and hybrid recommenders.

## Dataset
[Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii) by Daqing Chen, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), [DOI](https://doi.org/10.24432/C5CG6D). Original workbook is kept local. See [dataset attribution](docs/dataset_attribution.md).

## Day 1 – Setup and Data Understanding
- Verified 1,067,371 source transaction lines across 2 workbook sheets and eight original fields.
- Recorded missing/blank customer IDs: 243,007; exact duplicate extra rows: 34,335. No raw rows removed.
- Completed source-quality and provisional eligibility audits; no train/validation/test files or models created.
- Planned chronological cutoffs: 2011-09-01 and 2011-11-01; future test reserved until Day 8.
- Generated 16 reports and five audit figures.
- [Data dictionary](docs/data_dictionary.md) | [Project plan](docs/project_plan.md) | [Day 1 notebook](notebooks/01_data_understanding.ipynb)

No customer identifiers or purchase histories are published.
<!-- /project6-day1 -->

<!-- project6-day2 -->
## Day 2 – Data Cleaning and Preprocessing
- Reproduced Day 1 source fingerprint, quality audit and provisional purchase eligibility.
- Retained 776,577 of 1,067,371 original purchase-source rows under a conservative, documented product-code eligibility policy; ambiguous codes quarantined locally.
- Created fixed chronological train/validation/test purchase files: 608,554 / 88,121 / 79,902 lines.
- Distinct binary user-product pairs by window: 387,122 / 76,981 / 67,524.
- Training-only item catalog: 4,403 products; no future metadata, no test relevance labels or model fitted.
- Exported 18 aggregate reports, six audit charts and local-only Parquet artifacts.
- [Cleaning methodology](docs/day2_data_cleaning.md) | [Day 2 notebook](notebooks/02_data_cleaning_preprocessing.ipynb)
<!-- /project6-day2 -->

<!-- project6-day3 -->
## Day 3 – Training-only Exploratory Data Analysis
- Analyzed 608,554 pre-cutoff training purchase lines, 5,224 customers, 4,403 products and 387,122 distinct positive interactions; validation and test were not opened.
- Binary interaction sparsity: 98.32%; median products per customer: 41.0.
- Top 20% of historical products account for 62.82% of distinct buyer-product interactions; 24.51% of pairs purchase across multiple invoices.
- Historical catalog descriptions available for 4,403/4,403 items; analyzed basket sizes, temporal activity and text coverage without fitting a model.
- Exported 24 aggregate reports and 12 visualizations, retaining customer/item/basket EDA tables privately.
- [EDA findings](docs/day3_eda_findings.md) | [Day 3 notebook](notebooks/03_exploratory_data_analysis.ipynb)
<!-- /project6-day3 -->
