# Day 3 – Training-only Exploratory Data Analysis

## Scope
Read only the fingerprint-verified pre-2011-09-01 training purchase lines, binary interaction records and historical catalog. The raw combined source, validation and test were not loaded. No vocabulary, feature representation or recommendation model fitted. All public reports are aggregate; local customer, product and basket audit tables remain ignored.

## Key findings
- 608,554 training purchase lines, 5,224 customers, 4,403 products and 387,122 positive user-product pairs.
- 23,001,272 possible matrix cells; density 1.6830% and sparsity 98.3170%. Unobserved cells are unknown feedback.
- Median products per customer: 41.0; customers with one distinct product: 115 (2.20%).
- Median distinct historical customers per item: 42.0; single-buyer products: 148. Top 20% (rounded up) of catalog products account for 62.82% of observed positive pairs; product support Gini 0.6086.
- 94,873 positive pairs (24.51%) have purchases across multiple invoice codes. Repeat buying is distinct from novel-product discovery.
- 29,534 composite customer-invoice baskets; median 15.0 distinct products per basket.
- 4,403 of 4,403 products have historical descriptions; 35 normalized text collision groups. No item identities or terms published.
- Monthly, weekday, hourly and supported geography distributions describe historical training activity, not forecasts or demographic scoring.

## Implications for Day 4
Use train-only distinct buyer counts for popularity ranking, exclude previously purchased items, deterministically break ties by stock code, and evaluate the same eligible validation users and candidate catalog. NDCG@10 primary, alongside precision, recall, hit rate, MAP and catalog coverage. Track cold-start/excluded coverage. Fit future content features within permitted historical data and use sparse interaction representations. See [modeling decisions](../reports/56_day4_modeling_decisions.csv).

## Limitations
Purchase behavior is positive implicit feedback, not explicit satisfaction. Historical products, returns policy, wholesaler activity, catalog changes, cold-start cases and one-product histories limit transferability. A description coverage percentage does not establish similarity quality. No test outcomes were used.

## Evidence
[Day 3 aggregate reports](../reports/58_day3_summary.json) and [Day 3 notebook](../notebooks/03_exploratory_data_analysis.ipynb).
