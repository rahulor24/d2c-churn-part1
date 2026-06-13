import os
import pandas as pd
import numpy as np

DATA_DIR = r"C:\Users\Lenovo\.gemini\antigravity\scratch\d2c_customer_churn\data"

files = {
    "customers": "customers.csv",
    "orders": "orders.csv",
    "support_tickets": "support_tickets.csv",
    "web_events": "web_events_snapshot.csv",
    "churn_labels": "churn_labels.csv",
    "rfm_modeling": "rfm_modeling_snapshot.csv",
    "intervention": "intervention_history.csv"
}

dfs = {}
for name, filename in files.items():
    path = os.path.join(DATA_DIR, filename)
    dfs[name] = pd.read_csv(path)
    print(f"Loaded {name}: {dfs[name].shape[0]} rows, {dfs[name].shape[1]} columns")

print("\n=== MISSING VALUES ANALYSIS ===")
for name, df in dfs.items():
    null_counts = df.isnull().sum()
    null_cols = null_counts[null_counts > 0]
    if not null_cols.empty:
        print(f"\n{name} null columns:")
        for col, val in null_cols.items():
            pct = (val / len(df)) * 100
            print(f"  {col}: {val} nulls ({pct:.2f}%)")
    else:
        print(f"No nulls in {name}")

print("\n=== DUPLICATE RECORDS ANALYSIS ===")
# Check for exact duplicates in all dataframes
for name, df in dfs.items():
    exact_dups = df.duplicated().sum()
    print(f"{name} exact duplicates: {exact_dups}")

# Check for duplicate-like records in orders.csv (e.g. order_id ending in _DUP)
orders_df = dfs["orders"]
dup_ids = orders_df[orders_df["order_id"].str.contains("_DUP", na=False)]
print(f"orders_df duplicate order_ids (ending with _DUP): {dup_ids.shape[0]}")
print("Sample duplicate-like order IDs in orders:")
if not dup_ids.empty:
    print(dup_ids.head(5))

print("\n=== OUTLIER ANALYSIS ===")
# Outliers in orders.csv: gross_amount, delivery_days
for col in ["gross_amount", "delivery_days"]:
    col_data = orders_df[col]
    q1 = col_data.quantile(0.25)
    q3 = col_data.quantile(0.75)
    iqr = q3 - q1
    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr
    outliers = orders_df[(col_data < lower_bound) | (col_data > upper_bound)]
    print(f"orders_df {col}: Q1={q1:.2f}, Q3={q3:.2f}, IQR={iqr:.2f}, Bounds=[{lower_bound:.2f}, {upper_bound:.2f}]")
    print(f"  Outliers count: {outliers.shape[0]} ({outliers.shape[0]/len(orders_df)*100:.2f}%)")
    print("  Min / Max values in outliers:")
    print(f"    Min: {outliers[col].min()}, Max: {outliers[col].max()}")

print("\n=== JOIN / REFERENCE INTEGRITY ANALYSIS ===")
cust_ids = set(dfs["customers"]["customer_id"])
print(f"Unique customers in customers.csv: {len(cust_ids)}")

for name in ["orders", "support_tickets", "web_events", "churn_labels", "rfm_modeling", "intervention"]:
    df_cust_ids = set(dfs[name]["customer_id"].dropna().unique())
    missing_in_cust = df_cust_ids - cust_ids
    print(f"Customers in {name} not in customers.csv: {len(missing_in_cust)}")
    if missing_in_cust:
        print(f"  Sample missing: {list(missing_in_cust)[:5]}")
    
    missing_in_df = cust_ids - df_cust_ids
    print(f"Customers in customers.csv missing from {name}: {len(missing_in_df)}")
    if missing_in_df and name in ["churn_labels", "web_events", "rfm_modeling", "intervention"]:
        print(f"  Sample missing from {name}: {list(missing_in_df)[:5]}")

print("\n=== CHURN DISTRIBUTION ===")
churn_counts = dfs["churn_labels"]["churn_next_60d"].value_counts()
churn_pct = dfs["churn_labels"]["churn_next_60d"].value_counts(normalize=True) * 100
for val, count in churn_counts.items():
    print(f"  Churn={val}: {count} ({churn_pct[val]:.2f}%)")

print("\n=== SPLIT DISTRIBUTION ===")
split_counts = dfs["churn_labels"]["split"].value_counts()
split_pct = dfs["churn_labels"]["split"].value_counts(normalize=True) * 100
for val, count in split_counts.items():
    print(f"  Split={val}: {count} ({split_pct[val]:.2f}%)")
