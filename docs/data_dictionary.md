# Data Dictionary – Online Retail II

Chen, D. (2012). Online Retail II [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D. Licensed CC BY 4.0.

| Canonical column | Role | Original header | Usage |
|---|---|---|---|
| invoice_no | Identifier / cancellation indicator | Invoice or InvoiceNo | Keep local; C prefix indicates cancellation. |
| stock_code | Product key | StockCode | Canonical string; review service codes and nonstandard formats. |
| description | Product text | Description | Use authorized historical catalog for content features only. |
| quantity | Units | Quantity | Positive finite purchase quantities; not an explicit rating. |
| invoice_date | Transaction timestamp | InvoiceDate | Chronological cutoff, never use future data for fitting. |
| unit_price | Price (GBP) | Price or UnitPrice | Positive finite price for purchase eligibility. |
| customer_id | Pseudonymous customer key | Customer ID or CustomerID | Keep private/local; missing IDs cannot form identifiable profiles. |
| country | Source geography | Country | Context metadata only; not used for identification. |
