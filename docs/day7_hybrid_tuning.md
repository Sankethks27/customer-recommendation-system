# Day 7 – Hybrid Recommendation and Hyperparameter Tuning

## Search design
Six collaborative graph settings (neighbors 50/100/200, shrinkage 0/10, minimum shared buyers 2), three hybrid weights (0.25/0.50/0.75 content), plus popularity and content baselines: 26 candidates. Graph/TF-IDF fit data excludes validation and test. Blend per-profile positive-unseen max-normalized components; deterministic ranking and historical popularity fallback. Same 1,624 validation users and 33,725 relevant novel pairs.

## Actual validation results
| Model | Candidate | Precision@10 | Recall@10 | Hit Rate@10 | MAP@10 | NDCG@10 | Coverage@10 |
|---|---|---:|---:|---:|---:|---:|---:|
| Popularity | popularity | 0.034606 | 0.018864 | 0.255542 | 0.013918 | 0.037090 | 0.017488 |
| Content | content_tfidf | 0.051786 | 0.043242 | 0.320197 | 0.031129 | 0.065271 | 0.404497 |
| Default collaborative | cf_n100_s10 | 0.045751 | 0.030319 | 0.309113 | 0.022764 | 0.054038 | 0.094935 |
| Best tuned collaborative | cf_n050_s00 | 0.053571 | 0.038732 | 0.333744 | 0.028919 | 0.064509 | 0.159891 |
| Best hybrid | hybrid_n050_s00_a050 | 0.062131 | 0.047869 | 0.367611 | 0.034707 | 0.074618 | 0.327731 |
| Selected model | hybrid_n050_s00_a050 | 0.062131 | 0.047869 | 0.367611 | 0.034707 | 0.074618 | 0.327731 |


Selected **hybrid_n050_s00_a050** (hybrid). Validation NDCG@10: **0.074618**. Selected configuration: {"candidate_id": "hybrid_n050_s00_a050", "cf_config": {"block_size": 128, "max_neighbors": 50, "min_common_buyers": 2, "shrinkage": 0.0}, "content_config": {"lowercase": true, "max_df": 1.0, "max_features": 15000, "min_df": 1, "ngram_range": [1, 2], "norm": "l2", "smooth_idf": true, "stop_words": "english", "strip_accents": "unicode", "sublinear_tf": true}, "content_weight": 0.5, "family": "hybrid"}.

## Independent test protocol
Commit the aggregate selection lock before Day 8. Refit the selected recipe on train + validation strictly before 2011-11-01, rebuild historical catalog/profiles, then evaluate the locked configuration on test. Do not select new hyperparameters using test or refit after testing. Validation is a model-selection estimate, not an independent final result.

[Leaderboard](../reports/126_validation_leaderboard.csv) | [Selection lock](../reports/141_day7_selection_lock.json) | [Summary](../reports/142_day7_summary.json). Private graphs and individual results remain local.
