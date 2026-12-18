# Portfolio Case Study — Customer Recommendation System

## Problem
Rank relevant unseen products from sparse purchase feedback.

## Technical approach
Chronological partitioning; training-only EDA; popularity, sparse TF-IDF content, item-based collaborative and weighted hybrid recommendations; 26 validation candidate configurations; one frozen independent evaluation; Streamlit serving.

## Outcome
The project recommends unseen historical retail products from implicit purchase feedback. It compares popularity, content-based TF-IDF, item-based collaborative filtering and weighted hybrid ranking. The selected candidate is **hybrid_n050_s00_a050**, fitted on 696,675 pre-test purchase lines and 4,593 products. The validation NDCG@10 was 0.074618 versus 0.037090 for the popularity baseline (101.18% relative improvement on validation). The independent test NDCG@10 was 0.067740, hit rate 34.51% and coverage 30.70% on 1,556 eligible customers out of 1,904 test customers. The model was not selected or modified using test results.

## Resume-ready bullet
Built and deployed a hybrid retail recommendation system using 1,067,371 source transaction lines, comparing 26 validation candidates and achieving 101.18% relative improvement in validation NDCG@10 over popularity; evaluated independently on 1,556 eligible customers and deployed a five-page Streamlit demo.

## Links
- [Portfolio repository](https://github.com/Sankethks27/customer-recommendation-system)
- [Streamlit demo](https://sanketh-customer-recommendation-system.streamlit.app/)
- [Model card](model_card.md)
