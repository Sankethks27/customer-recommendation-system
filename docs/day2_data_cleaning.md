# Day 2 – Data Cleaning and Preprocessing

## Source and reproducibility
- Source workbook: `data/raw/online_retail_II.xlsx`; SHA-256 `bcbe73b35f5b7babf197fb0cb983a11f5d9ff929078d4aa53d171b1f2df2e980`. Source data attribution in [dataset_attribution.md](dataset_attribution.md).
- Exact Day 1 quality flags and first eight disjoint purchase eligibility decisions reproduced.
- Original lines: 1,067,371; provisional candidates: 779,425; retained 776,577; excluded 290,794.
- Reusable module: `src/recommendation_preprocessing.py`; policy version 1.0.0; SHA-256 `ee0f5ed22686f7890f8accb652a58f006963b678f6ced863aa7179ddb0c9ee3b`.

## Cleaning decisions
Remove original exact duplicate rows first; exclude cancelled invoices, invalid timestamps/invoices/customer IDs, missing stock codes and nonfinite or nonpositive quantities/prices. Do not infer true dislike or net returns. Normalize IDs and whitespace; keep otherwise valid purchases with missing description. Conservatively retain five-digit stock codes with optional alphabetic suffix, exclude the explicit service/admin/gift-code rule and quarantine unresolved nonstandard codes separately. The format rule is a proxy and may exclude real merchandise; private local review file documents ambiguity.
- Explicit service/admin exclusions: 2,829.
- Unresolved nonstandard exclusions: 19.
- Normalized duplicate-like extra rows after original exact deduplication: 0; retained because normalization can collapse distinct source observations. Future binary customer-item aggregation avoids double-counting repeats as labels.

## Frozen chronology
Train before 2011-09-01; validation from 2011-09-01 to before 2011-11-01; test from 2011-11-01 onward. Same timestamp never split across windows. Same customers/items may recur across windows; no row ID overlap. Cleaned lines: train 608,554, validation 88,121, test 79,902. The selected configuration is refit on train + validation only after validation selection and before the independent test.

## Local schemas
- Purchase line: source_row_id, source_sheet, source_excel_row, invoice_no, stock_code, description, quantity, invoice_date, unit_price, customer_id, country, partition.
- Implicit interaction: customer_id, stock_code, line_count, invoice_count, total_quantity, first_purchase_at, last_purchase_at, implicit_feedback. One distinct customer/product per window, positive binary feedback, line/invoice counts and date range. Missing interactions are unknown, not negative.
- Historical item catalog: stock_code, description, description_observed_at, description_source_row_id, first_purchase_at, last_purchase_at, distinct_customers, purchase_line_count. Latest nonblank description from permitted history only; missing content retained.
- Provenance and decision audits are local. Product codes, descriptions, customer history and individual predictions are not published without review.

## Handoff
Day 3 opens only train lines, train interactions and train catalog. See [artifact manifest](../reports/29_local_artifact_manifest.csv) and [handoff](../reports/32_day3_handoff.csv). Days 3–7 never use test content or test labels. No model fitted, recommendations evaluated or future test targets created today.
