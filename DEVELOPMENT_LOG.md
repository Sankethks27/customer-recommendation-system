> Historical snapshot preserved at Day 10. Earlier status statements describe that stage. For current information see [README.md](README.md).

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

<!-- project6-day4 -->
## Day 4 – Popularity-Based Recommendation System
- Fit global product ranking using distinct historical customers; exclude previously purchased items; stable product-code tie-break.
- Validation: 1,624/2,133 eligible users, 33,725 novel in-catalog relevant pairs.
- Primary validation NDCG@10: **0.037090**; Recall@10: 0.018864; catalog coverage@10: 0.017488.
| K | Precision | Recall | Hit rate | MAP | NDCG | Catalog coverage |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 0.038793 | 0.011427 | 0.168719 | 0.018933 | 0.038096 | 0.010220 |
| 10 | 0.034606 | 0.018864 | 0.255542 | 0.013918 | 0.037090 | 0.017488 |
| 20 | 0.029803 | 0.030836 | 0.359606 | 0.011163 | 0.037651 | 0.033159 |

- [Evaluation protocol and findings](docs/day4_popularity_recommendation.md) | [Notebook](notebooks/04_popularity_based_recommendation.ipynb). Test remains untouched.
<!-- /project6-day4 -->

<!-- project6-day5 -->
## Day 5 – Content-Based Filtering
- Historical TF-IDF: 4,403 products, 9,688 features; normalized profiles and cosine ranking, with popularity fallback.
- Same 1,624 validation users. NDCG@10: popularity 0.037090, content 0.065271, delta +0.028180.
| K | Model | Precision | Recall | Hit rate | MAP | NDCG | Coverage |
|---:|---|---:|---:|---:|---:|---:|---:|
| 5 | Popularity | 0.038793 | 0.011427 | 0.168719 | 0.018933 | 0.038096 | 0.010220 |
| 5 | Content | 0.059113 | 0.027453 | 0.213054 | 0.040258 | 0.066566 | 0.292982 |
| 10 | Popularity | 0.034606 | 0.018864 | 0.255542 | 0.013918 | 0.037090 | 0.017488 |
| 10 | Content | 0.051786 | 0.043242 | 0.320197 | 0.031129 | 0.065271 | 0.404497 |
| 20 | Popularity | 0.029803 | 0.030836 | 0.359606 | 0.011163 | 0.037651 | 0.033159 |
| 20 | Content | 0.041564 | 0.065418 | 0.431650 | 0.026688 | 0.066430 | 0.540086 |

- [Content findings](docs/day5_content_based_filtering.md) | [Notebook](notebooks/05_content_based_filtering.ipynb). Test remains reserved.
<!-- /project6-day5 -->

<!-- project6-day6 -->
## Day 6 – Item-Based Collaborative Filtering
- Sparse binary interactions and historical buyer cosine, minimum support and shrinkage; 410,755 directed neighbor edges.
- Same 1,624 eligible validation users; NDCG@10 popularity 0.037090, content 0.065271, collaborative 0.054038.
| K | Model | Precision | Recall | Hit rate | MAP | NDCG | Coverage |
|---:|---|---:|---:|---:|---:|---:|---:|
| 5 | Popularity | 0.038793 | 0.011427 | 0.168719 | 0.018933 | 0.038096 | 0.010220 |
| 5 | Content | 0.059113 | 0.027453 | 0.213054 | 0.040258 | 0.066566 | 0.292982 |
| 5 | Collaborative | 0.050985 | 0.018217 | 0.199507 | 0.031349 | 0.055817 | 0.065183 |
| 10 | Popularity | 0.034606 | 0.018864 | 0.255542 | 0.013918 | 0.037090 | 0.017488 |
| 10 | Content | 0.051786 | 0.043242 | 0.320197 | 0.031129 | 0.065271 | 0.404497 |
| 10 | Collaborative | 0.045751 | 0.030319 | 0.309113 | 0.022764 | 0.054038 | 0.094935 |
| 20 | Popularity | 0.029803 | 0.030836 | 0.359606 | 0.011163 | 0.037651 | 0.033159 |
| 20 | Content | 0.041564 | 0.065418 | 0.431650 | 0.026688 | 0.066430 | 0.540086 |
| 20 | Collaborative | 0.041564 | 0.050558 | 0.443350 | 0.019376 | 0.057411 | 0.140359 |

- [Evaluation findings](docs/day6_collaborative_filtering.md) | [Notebook](notebooks/06_collaborative_filtering.ipynb). Test remains reserved.
<!-- /project6-day6 -->

<!-- project6-day7 -->
## Day 7 – Hybrid Recommendation and Hyperparameter Tuning
- Compared 26 predefined candidates on the same 1,624 eligible validation users; tuned graph settings and weighted content/collaborative blends.
- Selected **hybrid_n050_s00_a050** using NDCG@10 = 0.074618 on validation only.
| Model | Candidate | Precision@10 | Recall@10 | Hit Rate@10 | MAP@10 | NDCG@10 | Coverage@10 |
|---|---|---:|---:|---:|---:|---:|---:|
| Popularity | popularity | 0.034606 | 0.018864 | 0.255542 | 0.013918 | 0.037090 | 0.017488 |
| Content | content_tfidf | 0.051786 | 0.043242 | 0.320197 | 0.031129 | 0.065271 | 0.404497 |
| Default collaborative | cf_n100_s10 | 0.045751 | 0.030319 | 0.309113 | 0.022764 | 0.054038 | 0.094935 |
| Best tuned collaborative | cf_n050_s00 | 0.053571 | 0.038732 | 0.333744 | 0.028919 | 0.064509 | 0.159891 |
| Best hybrid | hybrid_n050_s00_a050 | 0.062131 | 0.047869 | 0.367611 | 0.034707 | 0.074618 | 0.327731 |
| Selected model | hybrid_n050_s00_a050 | 0.062131 | 0.047869 | 0.367611 | 0.034707 | 0.074618 | 0.327731 |

- [Tuning report](docs/day7_hybrid_tuning.md) | [Selection lock](reports/141_day7_selection_lock.json). Independent test remains reserved.
<!-- /project6-day7 -->

<!-- project6-day8 -->
## Day 8 – Final Model Evaluation
- Locked candidate **hybrid_n050_s00_a050**, refit on 696,675 pre-test lines (4,593 historical products).
- Independently evaluated 1,556/1,904 test users with 33,894 relevant novel pairs.
- Primary **test NDCG@10: 0.067740**; validation selection score 0.074618. No post-test refit.

| K | Eligible test users | Precision | Recall | Hit Rate | MAP | NDCG | Coverage |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 1556 | 0.061311 | 0.026808 | 0.223008 | 0.040076 | 0.067641 | 0.205966 |
| 10 | 1556 | 0.055848 | 0.043833 | 0.345116 | 0.031361 | 0.067740 | 0.306989 |
| 20 | 1556 | 0.048104 | 0.073743 | 0.484576 | 0.027540 | 0.072306 | 0.436969 |

- [Final evaluation](docs/day8_final_model_evaluation.md) | [Model card](docs/model_card.md) | [Independent test report](reports/153_final_test_metrics_at_k.csv).
- Local deployment bundle ready for Day 9 review; cloud deployment pending.
<!-- /project6-day8 -->

<!-- DAY9-APP -->
## Streamlit application
Five pages; item-only recommendations from the locked model.
- Independent test NDCG@10: 0.067740
- Historical catalog: 4,593 products
- Local run: `python -m streamlit run app/app.py`
- Deployment: local app validated; cloud not yet verified. See [Day 9 documentation](docs/day9_application_deployment.md).
<!-- /DAY9-APP -->

<!-- DAY9-CLOUD -->
Cloud deployment manually verified. [Open the live app](https://sanketh-customer-recommendation-system.streamlit.app/)
<!-- /DAY9-CLOUD -->
