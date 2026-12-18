# Model Card — Customer Recommendation System

## Model details
Model version 1.0.0. Task: implicit-feedback novel-product top-K ranking. Locked recipe: `hybrid_n050_s00_a050`.
Content weight 50%; collaborative weight 50%; nearest neighbors 50; minimum common buyers 2; shrinkage 0.0.

## Intended and out-of-scope use
Educational comparison and visitor-selected historical product discovery. Not a current-stock recommendation guarantee, customer identifier lookup, sales guarantee or automated customer targeting tool.

## Training and independent evaluation
Daqing Chen (2012), [Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii), UCI Machine Learning Repository, [DOI: 10.24432/C5CG6D](https://doi.org/10.24432/C5CG6D), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The project cleans and transforms the dataset into derived features, item similarities and aggregate evaluation reports.

696,675 historical purchase lines; 5,633 historical customers, 4,593 products, 439,607 distinct positive pairs. Historical cutoff 2011-11-01 exclusive. Test was not used for fitting, tuning or post-test adjustments. Eligible test customers: 1,556 / 1,904. Novel relevant pairs: 33,894.

Validation NDCG@10: 0.074618.

| K | Precision | Recall | Hit rate | MAP | NDCG | Coverage |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 0.061311 | 0.026808 | 22.30% | 0.040076 | 0.067641 | 20.60% |
| 10 | 0.055848 | 0.043833 | 34.51% | 0.031361 | 0.067740 | 30.70% |
| 20 | 0.048104 | 0.073743 | 48.46% | 0.027540 | 0.072306 | 43.70% |


## Risks and limitations
- **Cold-start items:** Products absent from the historical catalog cannot be ranked. Add current catalog and content-based cold-item support.
- **Cold-start customers:** Offline evaluation excludes users without usable history. Evaluate separate cold-start cohort and preference-based onboarding.
- **Popularity and exposure bias:** Frequently observed items may dominate. Monitor diversity, novelty, coverage and exposure.
- **Historical distribution shift:** 2009–2011 retail history is not current stock or demand. Refresh data and evaluate temporal drift.
- **Offline evaluation:** Relevance is not live conversion, revenue or causal lift. Controlled online evaluation with appropriate consent and monitoring.
- **Privacy and release:** Item-level aggregate models do not guarantee anonymity. Reassess disclosures, rare support and hosting terms before changes.
- **Reliability:** Manual cloud verification is not ongoing monitoring. Monitor uptime, latency and dependencies.

## Deployment and integrity
Public demo: [https://sanketh-customer-recommendation-system.streamlit.app/](https://sanketh-customer-recommendation-system.streamlit.app/). Deployment was manually verified and recorded on 2026-12-18T09:55:56.057036+00:00. This is a recorded verification, not an uptime or security guarantee.
The Day 8 local model and Day 9 released artifacts are fingerprint-checked during Day 10. The notebook does not conduct an independent privacy or hosting security audit. Customer-level records stay out of the original portfolio repository. Only the separately approved item-only deployment bundle was recorded as public.
See [previous model card](model_card_history.md) for historical documentation and [Day 8 summary](../reports/166_day8_summary.json) for original evidence.
