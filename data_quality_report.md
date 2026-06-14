# Data Quality Audit: Findings & Recommended Cleaning Steps

**Prepared by:** Data Analytics Team  
**Snapshot Date:** September 30, 2025  

Before building any models or segmentation, I ran a thorough audit on the raw datasets to make sure we don't feed garbage data into our pipelines. Overall, the datasets link together perfectly (zero orphaned keys or broken joins), but we found a few specific data quality issues that need to be cleaned up first.

Here is a breakdown of what we found and how we should handle it.

---

## 1. Missing Data & Imputation

Most tables are 100% complete, but the `customers` and `orders` tables have some missing values we need to handle before training:

* **Loyalty Tiers (`loyalty_tier`):** About 57.7% (1,386 customers) have a blank loyalty tier. Looking at the data, this is simply because they haven't signed up for the loyalty program. Instead of dropping them or trying to guess their tier, we should impute this as `"Not Enrolled"`. This lets the model treat it as a distinct category.
* **Customer Skin Type (`skin_type`):** 16.7% (401 customers) left this blank during signup. Since it's optional, we'll label these as `"Unknown"`.
* **Order Ratings (`rating`):** A tiny fraction (0.8% or 80 orders) have missing ratings. This just means the customer didn't leave a review after purchase. We should handle this by setting the missing rating to `0` and adding a boolean indicator column (`rating_provided = False`) so the model knows it wasn't a real zero-star review.

---

## 2. The Duplicate Order Suffix Issue (`_DUP`)

While there are no identical row duplicates, we found an odd pattern in the `orders` table:
* There are **12 records** where the `order_id` ends in `_DUP` (like `ORD008249_DUP`).
* Every single one of these matches an existing order (same customer, date, amount, rating, etc.) except for the `_DUP` suffix. 
* This looks like a tracking glitch or a test run. We must drop these 12 `_DUP` records during preprocessing. Otherwise, we will double-count their spend and order frequency, which will skew the RFM segments and model features.

---

## 3. Transaction Outliers & Spend Patterns

We ran outlier checks on order values and delivery speeds:

### Order Amounts (`gross_amount` in `orders.csv`)
* **The numbers:** The middle 50% of orders are between $432 and $907 (median is ~$650). However, the upper mathematical boundary is $1,619, and we have **536 orders** that exceed this. 
* **The extremes:** The highest order in the dataset is **$24,789.38**. 
* **Action plan:** Do not drop these high-value orders. These represent our highest-value bulk/corporate customers, and we can't afford to ignore them. However, to keep these extreme values from throwing off our XGBoost/regression scaling, we should cap them (winsorize) at the 99th percentile during the feature engineering step.

### Delivery Time (`delivery_days` in `orders.csv`)
* Almost all orders are delivered in 3 to 6 days. Only 3 orders took 11 days (the maximum). This is a normal distribution of shipping times, so no action or capping is needed here.

---

## 4. Table Joins & Referential Integrity

I ran cross-checks across all tables (`customers`, `web_events_snapshot`, `support_tickets`, `orders`, and `churn_labels`) to ensure everything joins cleanly on `customer_id`:
* **Perfect Matches:** Every customer ID in the profile table has a matching row in `web_events_snapshot`, `churn_labels`, and `rfm_modeling_snapshot`. There are no missing records.
* **Orphaned Orders:** None. Every customer has at least one order in the history table.
* **Support Ticket Match:** Out of 2,400 customers, only 1,247 have ever opened a support ticket. For the remaining 1,153 customers, we must impute their ticket count to `0`, resolution hours to `0`, and set their sentiment score to a neutral `0.0`.

