"""Item-only recommendation demo. No visitor account, transaction data or refitting."""
from pathlib import Path
import hashlib
import json
import sys

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.final_recommender import FinalRecommender

st.set_page_config(page_title="Customer Recommendation System", page_icon="🛍️", layout="wide")

@st.cache_resource
def load_bundle():
    dashboard = json.loads((ROOT / "app/assets/dashboard.json").read_text(encoding="utf-8"))
    model_dir = ROOT / "models/final"
    metadata_hash = hashlib.sha256((model_dir / "final_model_metadata.json").read_bytes()).hexdigest()
    if metadata_hash != dashboard["metadata_sha256"]:
        raise ValueError("Model metadata does not match the evaluated model.")
    bundle = FinalRecommender(model_dir)
    if bundle.recipe != dashboard["selected_recipe"]:
        raise ValueError("Model selection differs from the evaluated model.")
    return bundle, dashboard

try:
    model, info = load_bundle()
except Exception:
    st.error("The evaluated model bundle could not be verified. Check the deployment files and environment.")
    st.stop()

PAGE_NAMES = ["Overview", "Recommendations", "Popular Products", "Model Performance", "About & Limitations"]
page = st.sidebar.radio("Navigation", PAGE_NAMES, key="navigation")
st.sidebar.caption("Model 1.0.0 · Historic Online Retail II data")
catalog = model.catalog.set_index("stock_code")
labels = {code: f"{str(catalog.loc[code, 'description'])} ({code})" for code in model.codes}
def display_rows(result):
    return pd.DataFrame([
        {"Rank": n, "Product": catalog.loc[code, "description"], "Product code": code,
         "Ranking score": round(float(score), 4), "Method": method.replace("_", " ").title()}
        for n, (code, score, method) in enumerate(result, 1)
    ])

if page == "Overview":
    st.title("Customer Recommendation System")
    st.write("Discover related historical retail products by selecting items you like.")
    a,b,c,d = st.columns(4)
    a.metric("Historical products", f"{info['historical_catalog_items']:,}")
    b.metric("Historical purchase lines", f"{info['historical_purchase_lines']:,}")
    c.metric("Test NDCG@10", f"{info['test_ndcg_at_10']:.4f}")
    d.metric("Test hit rate@10", f"{info['test_hit_rate_at_10']:.1%}")
    st.subheader("How recommendations work")
    st.write("The fixed hybrid model combines product text similarity and historical item-to-item purchase similarity. Popularity fills any remaining positions.")
    st.info("Choose products in Recommendations. No customer account, ID, email or purchase history is requested.")
    st.caption("Offline historical evaluation; not measured live sales or conversion.")

elif page == "Recommendations":
    st.title("Find recommended products")
    selected = st.multiselect("Choose up to 10 products", model.codes, format_func=labels.get,
                              max_selections=10, key="selected_products")
    # The actual catalog is large; bounded K also works with a small test fixture.
    k = st.select_slider("Number of recommendations", options=[5, 10, 20], value=10, key="top_k")
    result = model.recommend(selected, k)
    if not selected:
        st.info("No products selected — showing popularity recommendations.")
    if not result:
        st.warning("No remaining products are available.")
    else:
        st.dataframe(display_rows(result), hide_index=True, use_container_width=True)
        st.caption("Ranking scores are relative relevance scores, not purchase probabilities. Popularity fallback can have a zero score.")

elif page == "Popular Products":
    st.title("Popular Products")
    k = st.select_slider("Show top products", options=[5, 10, 20], value=10)
    ranked = catalog.loc[model.popularity[:k], ["description", "distinct_customers"]].reset_index()
    ranked.insert(0, "Rank", range(1, len(ranked) + 1))
    ranked.columns = ["Rank", "Product code", "Product", "Historical distinct buyers"]
    st.dataframe(ranked, hide_index=True, use_container_width=True)
    st.caption("Popularity comes only from the historical fit period; it is not a current sales ranking.")

elif page == "Model Performance":
    st.title("Offline evaluation")
    st.write(f"Independent test: {info['eligible_customers']:,} eligible customers of {info['test_customers']:,}; "
             f"{info['novel_relevant_pairs']:,} novel relevant pairs.")
    df = pd.DataFrame(info["test_metrics_at_k"]).set_index("k")
    st.dataframe(df[["precision","recall","hit_rate","map","ndcg","catalog_coverage"]].round(4),
                 use_container_width=True)
    compare = pd.DataFrame({"K": [r["k"] for r in info["test_metrics_at_k"]],
                            "Validation":[r["ndcg"] for r in info["validation_metrics_at_k"]],
                            "Independent test":[r["ndcg"] for r in info["test_metrics_at_k"]]}).set_index("K")
    st.bar_chart(compare, stack=False)
    st.caption("Validation and test cover different periods and cohorts; the final model used combined training and validation history. Scores are not a paired comparison.")

else:
    st.title("About & Limitations")
    st.write("Educational portfolio demonstration of implicit-feedback product recommendation.")
    st.write(f"Locked model: `{info['selected_recipe']['candidate_id']}`")
    st.write("Historical cutoff: 2011-11-01 (exclusive). The test set was not used for fitting or tuning.")
    st.markdown("- Historic data does not represent current availability.\n- Cold items cannot be recommended.\n- Popularity and exposure bias remain possible.\n- Offline relevance is not evidence of live conversion or revenue.\n- The UI accepts item selections only; the deployed service may still have ordinary hosting logs.")
    st.markdown("Dataset: Daqing Chen, *Online Retail II* (2012), UCI Machine Learning Repository. [DOI: 10.24432/C5CG6D](https://doi.org/10.24432/C5CG6D). CC BY 4.0. Derived recommendation artifacts and aggregate evaluation.")
