# Day 6 – Item-Based Collaborative Filtering

## Model
Historical binary CSR matrix: 5,224 customers by 4,403 items, 387,122 observed pairs. Item cosine uses distinct shared buyers, minimum support 2, shrinkage 10.0, and top 100 outgoing neighbors. Graph has 410,755 directed edges; 155 items without neighbors. Mean neighbor similarity over distinct selected historical products; exclude previously purchased items and fill zero-score slots by historical popularity. The historical user matrix remains transient.

## Validation
Same 1,624 eligible users and 33,725 novel relevant pairs. Reproduced prior model metrics. Test remains unopened.

| K | Model | Precision | Recall | Hit rate | MAP | NDCG | Coverage |
|---:|---|---:|---:|---:|---:|---:|---:|
| 5 | Popularity | 0.038793 | 0.011427 | 0.168719 | 0.018933 | 0.038096 | 0.010220 |
| 5 | Content | 0.059113 | 0.027453 | 0.213054 | 0.040258 | 0.066566 | 0.292982 |
| 5 | Collaborative | 0.050985 | 0.018217 | 0.199507 | 0.031349 | 0.055817 | 0.065183 |
| 10 | Popularity | 0.034606 | 0.018864 | 0.255542 | 0.013918 | 0.037090 | 0.017488 |
| 10 | Content | 0.051786 | 0.043242 | 0.320197 | 0.031129 | 0.065271 | 0.404497 |
| 10 | Collaborative | 0.045751 | 0.030319 | 0.309113 | 0.022764 | 0.054038 | 0.094935 |
| 20 | Popularity | 0.029803 | 0.030836 | 0.359606 | 0.011163 | 0.037651 | 0.033159 |
| 20 | Content | 0.041564 | 0.065418 | 0.431650 | 0.026688 | 0.066430 | 0.540086 |
| 20 | Collaborative | 0.041564 | 0.050558 | 0.443350 | 0.019376 | 0.057411 | 0.140359 |


NDCG@10: popularity 0.037090; content 0.065271; collaborative 0.054038. Collaborative changes: vs popularity +0.016947, vs content -0.011233. Top-10 fallback slots: 0.00%.

## Limitations
Sparse positive-only histories, rare associations, directed truncation, cold users/items and market shift limit conclusions. No causal or online conversion claims. Private graphs and predictions retained locally pending review.

[Collaborative module](../src/collaborative_recommender.py) | [Three-model comparison](../reports/108_three_model_comparison.csv) | [Summary](../reports/118_day6_summary.json).
