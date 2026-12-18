# Day 5 – Content-Based Filtering

## Method
TF-IDF on 4,403 historical product descriptions, 9,688 features, 31,890 nonzero weights. Each distinct historical purchased item contributes equally to a normalized profile. Positive cosine descending, canonical code ascending; popularity fills zero-similarity slots. No validation fitting.

## Validation
Identical Day 4 cohort: 1,624 eligible customers, 33,725 novel relevant pairs. Day 4 popularity metrics reproduced. Test unopened.

| K | Model | Precision | Recall | Hit rate | MAP | NDCG | Coverage |
|---:|---|---:|---:|---:|---:|---:|---:|
| 5 | Popularity | 0.038793 | 0.011427 | 0.168719 | 0.018933 | 0.038096 | 0.010220 |
| 5 | Content | 0.059113 | 0.027453 | 0.213054 | 0.040258 | 0.066566 | 0.292982 |
| 10 | Popularity | 0.034606 | 0.018864 | 0.255542 | 0.013918 | 0.037090 | 0.017488 |
| 10 | Content | 0.051786 | 0.043242 | 0.320197 | 0.031129 | 0.065271 | 0.404497 |
| 20 | Popularity | 0.029803 | 0.030836 | 0.359606 | 0.011163 | 0.037651 | 0.033159 |
| 20 | Content | 0.041564 | 0.065418 | 0.431650 | 0.026688 | 0.066430 | 0.540086 |


Primary NDCG@10: popularity 0.037090, content 0.065271; absolute change +0.028180. Paired comparison: 448 wins, 889 ties, 287 losses (descriptive only). Top-10 fallback slots: 0.00%.

## Limitations
Lexical similarity is not a purchase probability. Short descriptions, synonyms, cold users/items, purchase-only feedback and historical market shift limit results. Offline eligible-cohort metrics are not online conversion estimates.

## Reproducibility
[Content module](../src/content_recommender.py) | [Comparison](../reports/85_popularity_content_comparison.csv) | [Summary](../reports/96_day5_summary.json).
TF-IDF features, item mapping and individual predictions/metrics remain local.
