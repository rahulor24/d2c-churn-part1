# Part 1: Data Audit, EDA & Business Understanding

This folder contains the deliverables for Part 1 of the Capstone Project: **D2C Customer Churn Intelligence & Retention API**.

## Overview
The goal of this part is to perform a detailed data-quality audit and exploratory data analysis (EDA) of the raw customer, order, support-ticket, web events, campaign, and churn label data as of the snapshot date (`2025-09-30`).

---

## Directory Structure
* `data_audit.py`: Python script performing missing value analysis, duplicate checks, outlier detection, and reference integrity checks.
* `eda_visualizations.py`: Python script generating the visual charts for the business memo.
* `eda_audit.ipynb`: Jupyter notebook containing the combined interactive analysis and outputs.
* `data_quality_report.md`: Formal audit report highlighting anomalies (missingness, duplicates, outliers) and recommendations.
* `business_memo.md`: Strategic business memo detailing five churn-risk hypotheses backed by visualization evidence.
* `static/`: Generated PNG charts used in the reports.
* `requirements.txt`: Python package dependencies for running this part.

---

## Datasets Covered
* `customers.csv`: Profile information of 2,400 customers.
* `orders.csv`: Full order transaction history (including pre-snapshot and post-snapshot orders).
* `support_tickets.csv`: Support interactions for customers.
* `web_events_snapshot.csv`: Web/app session metrics in the 30 days prior to the snapshot date.
* `churn_labels.csv`: Churn outcomes (target variable `churn_next_60d` indicating no purchases in the 60 days post-snapshot) and train/val/test split flags.
* `intervention_history.csv`: Campaign and intervention history per customer.
* `rfm_modeling_snapshot.csv`: Compiled modelling table (safe from leakage).

---

## Running Instructions

### 1. Prerequisites
Ensure Python (3.9+) is installed. Install the dependencies by running:
```bash
pip install -r requirements.txt
```

### 2. Run Data Audit Analysis
To run the automated data quality check:
```bash
python data_audit.py
```

### 3. Generate Visualizations
To regenerate the EDA charts:
```bash
python eda_visualizations.py
```

### 4. Interactive Analysis
Open the Jupyter notebook `eda_audit.ipynb` to view the step-by-step analysis:
```bash
jupyter notebook eda_audit.ipynb
```
