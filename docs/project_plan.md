# Customer Recommendation System – Project Plan

## Business goal
Recommend new products to customers using historical positive purchase feedback. Do not infer satisfaction or treat non-purchases as explicit dislikes.

## Evaluation
Training before 2011-09-01, validation 2011-09-01 to before 2011-11-01, test from 2011-11-01 onward. Build historical catalog and profiles at each cutoff. Tune only on validation, lock configuration, refit on train + validation, then evaluate the final test once. No post-test refit. Primary NDCG@10, secondary ranking and coverage metrics. Keep new customers/products and excluded histories visible in aggregate coverage audits.

## Roadmap
1. Source audit and setup. 2. Cleaning and chronological processing. 3. Training-only EDA. 4. Popularity baseline. 5. Content-based filtering. 6. Collaborative filtering. 7. Sparse matrix factorization. 8. Hybrid selection and independent test evaluation. 9. Privacy-reviewed Streamlit application. 10. Documentation and release.

See the machine-readable [recommendation plan](recommendation_plan.json) and [dataset attribution](dataset_attribution.md).
