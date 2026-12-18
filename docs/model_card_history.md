> Historical snapshot preserved at Day 10. Earlier status statements describe that stage. For current information see [model_card.md](model_card.md).

# Customer Recommendation System – Model Card

<!-- project6-day8 -->
# Model Card – Customer Recommendation System

## Details
Version 1.0.0; selected recipe hybrid_n050_s00_a050; family hybrid. Implicit-feedback novel-product top-K ranking. Exact settings: {"candidate_id": "hybrid_n050_s00_a050", "cf_config": {"block_size": 128, "max_neighbors": 50, "min_common_buyers": 2, "shrinkage": 0.0}, "content_config": {"lowercase": true, "max_df": 1.0, "max_features": 15000, "min_df": 1, "ngram_range": [1, 2], "norm": "l2", "smooth_idf": true, "stop_words": "english", "strip_accents": "unicode", "sublinear_tf": true}, "content_weight": 0.5, "family": "hybrid"}.

## Intended use
Educational offline comparison and visitor-selected historical item recommendation demonstration. Not an operational current-stock recommender, personal-data lookup, sales guarantee or automated customer targeting tool.

## Training and data
UCI Online Retail II, CC BY 4.0 (https://archive.ics.uci.edu/dataset/502/online+retail+ii). Final fit on 696,675 positive historical purchase lines before 2011-11-01; 5,633 users, 4,593 products, 439,607 distinct historical pairs. Rebuild historical catalog and profiles; no test data in fit.

## Independent performance
Locked validation NDCG@10: 0.074618; final test NDCG@10: 0.067740. Test eligible users: 1,556/1,904. Novel relevant pairs: 33,894.

| K | Eligible test users | Precision | Recall | Hit Rate | MAP | NDCG | Coverage |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 1556 | 0.061311 | 0.026808 | 0.223008 | 0.040076 | 0.067641 | 0.205966 |
| 10 | 1556 | 0.055848 | 0.043833 | 0.345116 | 0.031361 | 0.067740 | 0.306989 |
| 20 | 1556 | 0.048104 | 0.073743 | 0.484576 | 0.027540 | 0.072306 | 0.436969 |


## Limitations and risks
Implicit feedback, cold-start exclusions, historical retail distribution shift, limited descriptions/associations, offline evaluation only. Scores are not purchase probabilities. No claim of current product availability or real-world revenue. No individual test predictions, customer identifiers or user profiles in released app. Item-level model publication requires explicit privacy/license/hosting review. No test-selected adjustments.

## Artifact and deployment
Local model bundle in models/final; item-only runtime src/final_recommender.py. Freeze model hashes. Deployment status: LOCAL_ONLY_PENDING_REVIEW.
<!-- /project6-day8 -->

<!-- DAY9-APP -->
## Serving interface
Visitor-selected historical products only. Local Streamlit app validated; external hosting and disclosure require review. The Day 8 model and metrics remain unchanged.
<!-- /DAY9-APP -->
