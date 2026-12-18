# Reproducibility

1. Clone the portfolio repository and use Python 3.14.3 (matching major/minor).
2. Create and activate a virtual environment; install `requirements.txt`.
3. Obtain the official source from UCI, with appropriate attribution. Save it as `data/raw/online_retail_II.xlsx` and verify its fingerprint in the Day 1 summary.
4. For research replication, start an isolated fresh Git project with the notebooks, original dependency pins and ignore rules, no prior generated reports or model/test receipts. Follow Days 1–9 in order and commit each completed day. Keep the original portfolio and frozen results intact. Do not select a model using test metrics.
5. For serving without refitting, use the authorized exact model files from the Day 9 release, placed in `models/final/`. Verify against the recorded model hashes. The analysis repository alone does not include model payloads.
6. Run `python -m streamlit run app/app.py` from the project root.
7. Day 10 validates existing results, not a fresh fit or holdout evaluation.

Dataset: Daqing Chen (2012), [Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii), UCI Machine Learning Repository, [DOI: 10.24432/C5CG6D](https://doi.org/10.24432/C5CG6D), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The project cleans and transforms the dataset into derived features, item similarities and aggregate evaluation reports.
