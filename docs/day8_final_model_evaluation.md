# Day 8 – Final Model Evaluation

## Locked model and refit
Candidate: **hybrid_n050_s00_a050**. Locked using validation NDCG@10=0.074618. Refit before opening test on 696,675 historical train + validation lines, 5,633 customers, 4,593 products and 439,607 distinct binary pairs, strictly before 2011-11-01. Recipe unchanged. Final artifact hashes frozen before test.

## Independent test results
79,902 test lines, 67,524 distinct positive test pairs, 1,904 test customers, 1,556 eligible (81.72%), and 33,894 novel relevant in-catalog pairs. Excluded: 348 users including 219 cold users.

| K | Eligible test users | Precision | Recall | Hit Rate | MAP | NDCG | Coverage |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 1556 | 0.061311 | 0.026808 | 0.223008 | 0.040076 | 0.067641 | 0.205966 |
| 10 | 1556 | 0.055848 | 0.043833 | 0.345116 | 0.031361 | 0.067740 | 0.306989 |
| 20 | 1556 | 0.048104 | 0.073743 | 0.484576 | 0.027540 | 0.072306 | 0.436969 |


Primary independent **NDCG@10=0.067740**. Validation and test involve different periods, eligible cohorts and historical catalogs; no paired comparison or online sales inference. No post-test tuning, reselection or refit.

## Deployment
Local trusted item-only runtime and frozen model bundle; Day 9 privacy/permission gate remains pending. [Refit manifest](../reports/149_final_refit_manifest.json) | [Test metrics](../reports/153_final_test_metrics_at_k.csv) | [Summary](../reports/166_day8_summary.json).
