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
