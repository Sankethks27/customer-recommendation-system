# Customer Recommendation System

**Project 6 · Version 1.0.0 · End-to-end recommendation machine learning**

[Live Streamlit application](https://sanketh-customer-recommendation-system.streamlit.app/) · [Executive summary](docs/executive_summary.md) · [Model card](docs/model_card.md) · [Portfolio case study](docs/portfolio_case_study.md)

## Overview
The project recommends unseen historical retail products from implicit purchase feedback. It compares popularity, content-based TF-IDF, item-based collaborative filtering and weighted hybrid ranking. The selected candidate is **hybrid_n050_s00_a050**, fitted on 696,675 pre-test purchase lines and 4,593 products. The validation NDCG@10 was 0.074618 versus 0.037090 for the popularity baseline (101.18% relative improvement on validation). The independent test NDCG@10 was 0.067740, hit rate 34.51% and coverage 30.70% on 1,556 eligible customers out of 1,904 test customers. The model was not selected or modified using test results.

## Dataset and evaluation design
Daqing Chen (2012), [Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii), UCI Machine Learning Repository, [DOI: 10.24432/C5CG6D](https://doi.org/10.24432/C5CG6D), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The project cleans and transforms the dataset into derived features, item similarities and aggregate evaluation reports.

- Original transaction lines: 1,067,371
- Eligible purchase lines: 776,577
- Chronological train / validation / test: 608,554 / 88,121 / 79,902
- Training cutoff: 2011-09-01 (exclusive); final historical fit cutoff: 2011-11-01 (exclusive).
- Independent test eligible cohort: 1,556 / 1,904; novel relevant pairs: 33,894.
- Original datasets, customer-level predictions and original local model files remain excluded from this portfolio repository.

![Data partitions](images/69_final_data_partitions.png)

## Model development
Popularity fallback → sparse TF-IDF cosine scores → item-based collaborative scores → normalized weighted hybrid → exclude already selected items → top-K recommendations.
The locked selection uses a 50% content weight, 50% collaborative weight and 50 nearest neighbors.

### Validation comparison
| Model | NDCG@10 |
|---|---:|
| Popularity baseline | 0.037090 |
| Content-based filtering | 0.065271 |
| Default collaborative filtering | 0.054038 |
| Best tuned collaborative | 0.064509 |
| Selected hybrid | 0.074618 |


![Model comparison](images/70_final_validation_model_comparison.png)

### Independent test results
| K | Precision | Recall | Hit rate | MAP | NDCG | Coverage |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 0.061311 | 0.026808 | 22.30% | 0.040076 | 0.067641 | 20.60% |
| 10 | 0.055848 | 0.043833 | 34.51% | 0.031361 | 0.067740 | 30.70% |
| 20 | 0.048104 | 0.073743 | 48.46% | 0.027540 | 0.072306 | 43.70% |


![Independent test metrics](images/71_final_independent_test_metrics.png)

Independent test is not a paired comparison to validation. Ranking scores are not purchase probabilities and offline metrics do not demonstrate real sales lift.

## Streamlit application
Public demo: [https://sanketh-customer-recommendation-system.streamlit.app/](https://sanketh-customer-recommendation-system.streamlit.app/). Deployment was manually verified and recorded on 2026-12-18T09:55:56.057036+00:00. This is a recorded verification, not an uptime or security guarantee.

Five pages: Overview, Recommendations, Popular Products, Model Performance, About & Limitations.
The app accepts selected product codes, excludes already selected products and uses a historical popularity fallback for empty profiles.

## Reproduce locally
Python 3.14.3 · numpy 2.5.5 | pandas 3.1.2 | scikit-learn 1.10.0 | scipy 1.18.1 | streamlit 1.68.0.

Activate the project environment and install the pinned dependencies (`python -m pip install -r requirements.txt`). Obtain the official dataset and follow [reproducibility instructions](docs/reproducibility.md). The original portfolio clone does not include local model artifacts. Once the authorized model bundle exists at `models/final/`, run:

```powershell
python -m streamlit run app/app.py
```

## Notebook workflow
| Day | Notebook |
|---:|---|
| 1 | [01_data_understanding.ipynb](notebooks/01_data_understanding.ipynb) |
| 2 | [02_data_cleaning_preprocessing.ipynb](notebooks/02_data_cleaning_preprocessing.ipynb) |
| 3 | [03_exploratory_data_analysis.ipynb](notebooks/03_exploratory_data_analysis.ipynb) |
| 4 | [04_popularity_based_recommendation.ipynb](notebooks/04_popularity_based_recommendation.ipynb) |
| 5 | [05_content_based_filtering.ipynb](notebooks/05_content_based_filtering.ipynb) |
| 6 | [06_collaborative_filtering.ipynb](notebooks/06_collaborative_filtering.ipynb) |
| 7 | [07_hybrid_recommendation_tuning.ipynb](notebooks/07_hybrid_recommendation_tuning.ipynb) |
| 8 | [08_final_model_evaluation.ipynb](notebooks/08_final_model_evaluation.ipynb) |
| 9 | [09_application_deployment.ipynb](notebooks/09_application_deployment.ipynb) |
| 10 | [10_project_completion.ipynb](notebooks/10_project_completion.ipynb) |

## Documentation and limitations
- [Full development log](DEVELOPMENT_LOG.md)
- [Project completion report](docs/project_completion.md)
- [Executive summary](docs/executive_summary.md)
- [Model card](docs/model_card.md)
- [Dataset attribution](docs/dataset_attribution.md)
- [Release notes](docs/release_notes.md)
- [Changelog](CHANGELOG.md)

- **Cold-start items:** Products absent from the historical catalog cannot be ranked. Add current catalog and content-based cold-item support.
- **Cold-start customers:** Offline evaluation excludes users without usable history. Evaluate separate cold-start cohort and preference-based onboarding.
- **Popularity and exposure bias:** Frequently observed items may dominate. Monitor diversity, novelty, coverage and exposure.
- **Historical distribution shift:** 2009–2011 retail history is not current stock or demand. Refresh data and evaluate temporal drift.
- **Offline evaluation:** Relevance is not live conversion, revenue or causal lift. Controlled online evaluation with appropriate consent and monitoring.
- **Privacy and release:** Item-level aggregate models do not guarantee anonymity. Reassess disclosures, rare support and hosting terms before changes.
- **Reliability:** Manual cloud verification is not ongoing monitoring. Monitor uptime, latency and dependencies.

## Author
Sanketh — Data Science Portfolio Project
