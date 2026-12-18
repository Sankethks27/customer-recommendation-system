# Executive Summary — Customer Recommendation System

## Business problem
Help visitors discover relevant historical retail products using implicit purchase feedback without requiring a customer identifier in the demo.

## Approach and findings
The project recommends unseen historical retail products from implicit purchase feedback. It compares popularity, content-based TF-IDF, item-based collaborative filtering and weighted hybrid ranking. The selected candidate is **hybrid_n050_s00_a050**, fitted on 696,675 pre-test purchase lines and 4,593 products. The validation NDCG@10 was 0.074618 versus 0.037090 for the popularity baseline (101.18% relative improvement on validation). The independent test NDCG@10 was 0.067740, hit rate 34.51% and coverage 30.70% on 1,556 eligible customers out of 1,904 test customers. The model was not selected or modified using test results.

| K | Precision | Recall | Hit rate | MAP | NDCG | Coverage |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 0.061311 | 0.026808 | 22.30% | 0.040076 | 0.067641 | 20.60% |
| 10 | 0.055848 | 0.043833 | 34.51% | 0.031361 | 0.067740 | 30.70% |
| 20 | 0.048104 | 0.073743 | 48.46% | 0.027540 | 0.072306 | 43.70% |


## Business interpretation
At K=10, 34.51% of eligible test customers received at least one relevant novel item, and 30.70% of historical products appeared in at least one evaluated list. These are offline results, not a measured revenue or conversion uplift.

## Deployment and next steps
Public demo: [https://sanketh-customer-recommendation-system.streamlit.app/](https://sanketh-customer-recommendation-system.streamlit.app/). Deployment was manually verified and recorded on 2026-12-18T09:55:56.057036+00:00. This is a recorded verification, not an uptime or security guarantee.
Refresh historical data, measure long-tail exposure and cold-start performance, and validate impact through a properly designed online evaluation.

## Data source
Daqing Chen (2012), [Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii), UCI Machine Learning Repository, [DOI: 10.24432/C5CG6D](https://doi.org/10.24432/C5CG6D), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The project cleans and transforms the dataset into derived features, item similarities and aggregate evaluation reports.
