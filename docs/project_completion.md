# Project Completion — Version 1.0.0

The project recommends unseen historical retail products from implicit purchase feedback. It compares popularity, content-based TF-IDF, item-based collaborative filtering and weighted hybrid ranking. The selected candidate is **hybrid_n050_s00_a050**, fitted on 696,675 pre-test purchase lines and 4,593 products. The validation NDCG@10 was 0.074618 versus 0.037090 for the popularity baseline (101.18% relative improvement on validation). The independent test NDCG@10 was 0.067740, hit rate 34.51% and coverage 30.70% on 1,556 eligible customers out of 1,904 test customers. The model was not selected or modified using test results.

Public demo: [https://sanketh-customer-recommendation-system.streamlit.app/](https://sanketh-customer-recommendation-system.streamlit.app/). Deployment was manually verified and recorded on 2026-12-18T09:55:56.057036+00:00. This is a recorded verification, not an uptime or security guarantee.

- Ten notebooks covering data understanding through deployment and final audit.
- Expected numbered reports after Day 10: 197 (includes recorded cloud report).
- Expected numbered visualizations after Day 10: 72.
- Day 1–9 checks recorded: 1,741; Day 10 checks are recorded in [196_day10_validation_report.csv](../reports/196_day10_validation_report.csv).
- Day 10 does not change trained artifacts or reopen the test set.

Review the final report, commit and push, set repository description and website, and publish the v1.0.0 GitHub release. These are manual steps, not actions performed by the notebook.
