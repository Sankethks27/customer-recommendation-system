# Day 4 – Popularity-Based Recommendation System

## Model
Fit only on 387,122 distinct historical buyer-product interactions from 5,224 customers and 4,403 historical products. Score = distinct buyers; descending score, ascending stock code. Filter all products previously purchased by a customer. Cold-start fallback is global popularity.

## Validation protocol
Validation window: 2011-09-01 inclusive to 2011-11-01 exclusive. 2,133 validation customers; 1,624 eligible (76.14%). 33,725 relevant unseen in-catalog purchases. Excluded cold customers: 409; repeat-only: 90; no novel in-catalog item: 10. Same full candidate catalog and frozen cohort for subsequent models. Test remains reserved.

## Actual validation performance
| K | Precision | Recall | Hit rate | MAP | NDCG | Catalog coverage |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 0.038793 | 0.011427 | 0.168719 | 0.018933 | 0.038096 | 0.010220 |
| 10 | 0.034606 | 0.018864 | 0.255542 | 0.013918 | 0.037090 | 0.017488 |
| 20 | 0.029803 | 0.030836 | 0.359606 | 0.011163 | 0.037651 | 0.033159 |

Primary NDCG@10: **0.037090**. Metrics are offline estimates for the eligible cohort, not online conversion rates. Coverage uses unique recommendations / total historical catalog. Hit rate and recall are macro averages; MAP uses min(K, relevant items).

## Limitations
Popularity ranking is not personalized scoring; the seen-product filter alone adapts results. Head-product bias, unseen products, cold users, purchase-only implicit feedback and historical distribution shift limit conclusions. No test evaluation was performed.

## Reproducibility
[Shared evaluator](../src/recommendation_evaluation.py) | [Aggregate metrics](../reports/66_popularity_metrics_at_k.csv) | [Summary](../reports/76_day4_summary.json). Individual artifacts remain local-only.
