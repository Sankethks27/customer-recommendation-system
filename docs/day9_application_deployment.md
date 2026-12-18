# Day 9 — Application and deployment

## Results
Locked model: hybrid_n050_s00_a050; historical products: 4,593.
Independent test NDCG@10: 0.067740; hit rate@10: 34.51%; catalog coverage@10: 30.70%.
The app uses the exact Day 8 model, with no refit or new test evaluation.

## Run locally
From repository root, activate the original virtual environment:
`python -m streamlit run app/app.py`

Five pages: Overview, Recommendations, Popular Products, Model Performance, About & Limitations.
Empty selections use historical popularity; selected products are excluded from results.

## Release
Default: local only. Review license, attribution, catalog and co-occurrence disclosure, hosting terms and privacy before external hosting.
Run `python scripts/prepare_model_release.py`; it creates an ignored, allowlisted bundle only after explicit route approval. Review bundle, create a separately scoped GitHub repository, configure Streamlit Community Cloud's Python major/minor to match Day 8, verify all five pages, and record with `python scripts/record_deployment.py`. No cloud deployment is claimed by the notebook.
Restricted repository and app access are separate settings; verify both if applicable.

Dataset: Daqing Chen (2012), Online Retail II, UCI Machine Learning Repository, https://doi.org/10.24432/C5CG6D (CC BY 4.0).
