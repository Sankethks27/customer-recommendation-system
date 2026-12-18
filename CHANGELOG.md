# Changelog

<!-- project6-day1 -->
## Day 1 – Project Setup and Data Understanding (v0.1.0)
- Verified official workbook, audited both sheets and recorded environment pins.
- Defined implicit-feedback objective, eligibility policy, chronological evaluation and safe release boundaries.
- Exported aggregate reports and charts; no models or data split created.
<!-- /project6-day1 -->

<!-- project6-day2 -->
## Day 2 – Data Cleaning and Preprocessing (v0.2.0)
- Reproduced source checks, documented stock-code exclusions and prepared stable local purchase lines.
- Froze chronological splits, binary interaction files, training catalog and artifact fingerprints.
- Exported aggregate reports, privacy checks and handoff; no model or test evaluation.
<!-- /project6-day2 -->

<!-- project6-day3 -->
## Day 3 – Training-only EDA (v0.3.0)
- Reconciled frozen training purchase, binary interaction and catalog files.
- Analyzed sparsity, activity, popularity concentration, repeat purchasing, baskets, time and catalog coverage.
- Added aggregate charts, privacy checks and Day 4 modeling handoff; no validation/test load or model fitting.
<!-- /project6-day3 -->

<!-- project6-day4 -->
## Day 4 – Popularity benchmark (v0.4.0)
- Added train-only baseline, shared chronological evaluation module, frozen validation cohort and ranking metrics.
- Generated 18 aggregate reports and 7 charts; kept customer-level predictions private.
- Test holdout remains reserved for Day 8.
<!-- /project6-day4 -->

<!-- project6-day5 -->
## Day 5 – Content-based filtering (v0.5.0)
- Added historical sparse TF-IDF features, normalized profiles, cosine ranking and popularity fallback.
- Reproduced Day 4 cohort and baseline; reported paired comparison.
- Added 20 aggregate reports and 8 charts; individual artifacts private.
<!-- /project6-day5 -->

<!-- project6-day6 -->
## Day 6 – Item-based collaborative filtering (v0.6.0)
- Added sparse buyer cosine graph with minimum support, shrinkage, top-neighbor pruning and popularity fallback.
- Reconciled Day 4/5 predictions and compared models on identical validation cohort.
- Added 22 aggregate reports and 9 charts; private item graph and individual outputs remain local.
<!-- /project6-day6 -->

<!-- project6-day7 -->
## Day 7 – Hybrid recommendation and validation-only tuning (v0.7.0)
- Added reusable hybrid scorer, compared 26 candidates on frozen validation.
- Locked winning recipe before independent test; retained historical model artifacts privately.
- Generated 24 aggregate reports and 9 charts.
<!-- /project6-day7 -->

<!-- project6-day8 -->
## Day 8 – Independent test and local final model (v0.8.0)
- Verified Day 7 selection lock; refitted the exact recipe on pre-test history and froze model hashes.
- Evaluated locked model once on independent test; no post-test model changes.
- Added final item-only inference module, model card, 24 aggregate reports and 9 charts. Cloud release pending privacy review.
<!-- /project6-day8 -->

<!-- DAY9-APP -->
## Day 9 — v0.9.0
- Added and validated five-page Streamlit application, frozen inference, aggregate performance dashboard, release review and deployment recorder.
<!-- /DAY9-APP -->

<!-- DAY9-CLOUD -->
- Cloud deployment manually verified. [Open the live app](https://sanketh-customer-recommendation-system.streamlit.app/)
<!-- /DAY9-CLOUD -->

<!-- DAY10-COMPLETE -->
## Day 10 — v1.0.0
- Audited the complete Day 1–9 workflow, locked model, independent test results and recorded public deployment.
- Added final executive summary, portfolio case study, reproducibility, release notes and updated model card.
- Added 14 aggregate reports and four charts. No model refit, test reopen or automatic GitHub release.
- Live demo recorded: https://sanketh-customer-recommendation-system.streamlit.app/
<!-- /DAY10-COMPLETE -->
