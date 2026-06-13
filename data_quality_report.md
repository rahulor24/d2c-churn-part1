# Data Quality & Audit Report

**Project:** D2C Customer Churn Intelligence
**Date:** June 13, 2026
**Snapshot Date:** 2025-09-30

---

## Executive Summary
An audit of the raw D2C datasets was conducted to ensure data integrity prior to feature engineering and modeling. The raw datasets include customer profiles, transaction records, support logs, web analytics, campaign records, and churn targets. 

Overall, the database exhibits **high reference integrity** with zero dangling joins. However, specific data quality anomalies—such as synthetic duplicate order records, high-value transaction outliers, and significant missingness in customer profile features—have been identified. This report details these findings and provides actionable treatment recommendations.

---

## 1. Missing Value Analysis
Missing values were audited across all datasets. The results are summarized below:

| Dataset | Column | Null Count | Null % | Business Context & Implications | Recommendation |
|---|---|---|---|---|---|
| `customers.csv` | `loyalty_tier` | 1,386 | 57.75% | Indicates that the customer is not enrolled in the loyalty programme. | Impute with `"Not Enrolled"` and treat as a separate categorical level. |
| `customers.csv` | `skin_type` | 401 | 16.71% | Optional field during signup; reflects customer preference to opt-out. | Impute with `"Unknown"` or `"Not Provided"`. |
| `orders.csv` | `rating` | 80 | 0.80% | Transaction occurred, but the customer did not provide feedback. | Impute with a dummy value (e.g., `0`) or treat using a flag column `rating_provided`. |

*Note: All other files (`support_tickets.csv`, `web_events_snapshot.csv`, `churn_labels.csv`, `intervention_history.csv`) have **0% missing values**.*

---

## 2. Duplicate Records Analysis
No exact duplicate rows exist in any of the datasets. However, a key anomaly was found in the orders table:
* **Duplicate-Like Orders:** `orders.csv` contains **12 records** where the `order_id` ends with the suffix `_DUP` (e.g., `ORD008249_DUP`, `ORD002124_DUP`).
* **Audit Finding:** These duplicate-like records copy the exact details (customer ID, date, category, gross amount, and rating) of their corresponding base orders (without the `_DUP` suffix).
* **Treatment Recommendation:** Drop all 12 `_DUP` order lines during feature engineering to avoid double-counting transaction values, order frequencies, and ratings.

---

## 3. Outlier Analysis
Outlier detection was performed using the Interquartile Range (IQR) method:

### A. Gross Order Amount (`gross_amount` in `orders.csv`)
* **Distribution:** Q1 = 432.85, Q3 = 907.43, IQR = 474.58.
* **IQR Bounds:** Lower Bound = -279.02 (clamped to 0), Upper Bound = 1,619.30.
* **Outliers:** **536 records (5.36% of orders)** exceed the upper bound. The maximum order value is **24,789.38**, which is significantly higher than the median order size (~650.0).
* **Business Context:** These represent high-value bulk purchases or corporate orders. 
* **Treatment Recommendation:** Do not drop these records since they represent real revenue, but cap extreme values (winzorization at 99th percentile) or use robust scaling techniques (e.g. RobustScaler or Log Transformation) during feature modeling.

### B. Delivery Days (`delivery_days` in `orders.csv`)
* **Distribution:** Q1 = 3.0, Q3 = 6.0, IQR = 3.0.
* **IQR Bounds:** Upper Bound = 10.5 days.
* **Outliers:** Only **3 records (0.03%)** with a value of **11 days**.
* **Treatment Recommendation:** Keep these records. They represent rare courier delays and are safe to include.

---

## 4. Reference & Join Integrity
A cross-referencing audit of the primary key (`customer_id`) was conducted across all files:
* **Customers table size:** 2,400 unique customers.
* **Web Activity, Churn Labels, Interventions, RFM Snapshot:** Contains exactly 2,400 unique customers, matching `customers.csv` perfectly. There are **zero missing joins**.
* **Orders:** All customers have at least one order in `orders.csv`. There are **zero orphaned orders**.
* **Support Tickets:** **1,247 unique customers** have raised support tickets. The remaining **1,153 customers (48.04%)** have **never** interacted with support.
  * **Treatment Recommendation:** Impute ticket counts as `0`, resolution hours as `0`, and sentiment scores as neutral (`0.0` or a dummy placeholder) for the 1,153 inactive support profiles.
