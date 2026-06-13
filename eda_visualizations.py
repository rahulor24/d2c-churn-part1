import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set aesthetics
sns.set_theme(style="whitegrid")
plt.rcParams.update({
    'font.size': 11,
    'axes.labelsize': 12,
    'axes.titlesize': 14,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'figure.titlesize': 16
})

# Palettes
colors_churn = ["#2b5c8f", "#d95f02"] # blue/orange custom cohesive colors

DATA_DIR = r"C:\Users\Lenovo\.gemini\antigravity\scratch\d2c_customer_churn\data"
STATIC_DIR = r"C:\Users\Lenovo\.gemini\antigravity\scratch\d2c_customer_churn\part1\static"
os.makedirs(STATIC_DIR, exist_ok=True)

# Load modelling snapshot (contains pre-merged features as of snapshot)
rfm_df = pd.read_csv(os.path.join(DATA_DIR, "rfm_modeling_snapshot.csv"))
customers_df = pd.read_csv(os.path.join(DATA_DIR, "customers.csv"))
tickets_df = pd.read_csv(os.path.join(DATA_DIR, "support_tickets.csv"))

# Merge customers with churn labels for some categorical analysis
cust_labels_df = pd.merge(customers_df, rfm_df[['customer_id', 'churn_next_60d']], on='customer_id')

print("Generating Chart 1: Churn Distribution...")
plt.figure(figsize=(7, 5))
ax = sns.countplot(data=rfm_df, x="churn_next_60d", palette=colors_churn)
plt.title("Churn Label Distribution (Balanced Targets)")
plt.xlabel("Churned in Next 60 Days (1 = Yes, 0 = No)")
plt.ylabel("Number of Customers")
# Annotate values
for p in ax.patches:
    ax.annotate(f"{int(p.get_height())} ({p.get_height()/len(rfm_df)*100:.1f}%)", 
                (p.get_x() + p.get_width() / 2., p.get_height() - 80),
                ha='center', va='center', color='white', fontweight='bold', xytext=(0, 0), textcoords='offset points')
plt.tight_layout()
plt.savefig(os.path.join(STATIC_DIR, "chart1_churn_distribution.png"), dpi=150)
plt.close()

print("Generating Chart 2: Inactivity (Recency & Last Visit Days) vs Churn...")
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
sns.boxplot(data=rfm_df, x="churn_next_60d", y="recency_days", ax=axes[0], palette=colors_churn)
axes[0].set_title("Days Since Last Purchase")
axes[0].set_xlabel("Churn Label")
axes[0].set_ylabel("Recency (Days)")

sns.boxplot(data=rfm_df, x="churn_next_60d", y="last_visit_days_ago", ax=axes[1], palette=colors_churn)
axes[1].set_title("Days Since Last Web/App Visit")
axes[1].set_xlabel("Churn Label")
axes[1].set_ylabel("Last Visit (Days Ago)")

plt.suptitle("Hypothesis 1: Customer Inactivity strongly correlates with Churn")
plt.tight_layout()
plt.savefig(os.path.join(STATIC_DIR, "chart2_inactivity_vs_churn.png"), dpi=150)
plt.close()

print("Generating Chart 3: Support Experience vs Churn...")
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
# Calculate average churn rate by ticket count (binning counts to 0, 1, 2, 3+)
rfm_df['ticket_bin'] = rfm_df['ticket_count_90d'].apply(lambda x: str(x) if x < 3 else '3+')
sns.barplot(data=rfm_df, x="ticket_bin", y="churn_next_60d", order=['0', '1', '2', '3+'], ax=axes[0], palette="Blues", errorbar=None)
axes[0].set_title("Churn Rate by Support Tickets (90 Days)")
axes[0].set_xlabel("Number of Support Tickets")
axes[0].set_ylabel("Churn Rate (Proportion)")
for p in axes[0].patches:
    axes[0].annotate(f"{p.get_height()*100:.1f}%", 
                    (p.get_x() + p.get_width() / 2., p.get_height() + 0.01),
                    ha='center', va='bottom', color='black', fontweight='bold')

# Sentiment score of support tickets
# Merge ticket sentiment with churn labels
ticket_sentiment_df = pd.merge(tickets_df, rfm_df[['customer_id', 'churn_next_60d']], on='customer_id')
sns.boxplot(data=ticket_sentiment_df, x="churn_next_60d", y="sentiment_score", ax=axes[1], palette=colors_churn)
axes[1].set_title("Support Ticket Sentiment Score")
axes[1].set_xlabel("Churn Label")
axes[1].set_ylabel("Sentiment Score (-1.0 to 1.0)")

plt.suptitle("Hypothesis 2: Poor Support Experience and Higher Ticket Volumes drive Churn")
plt.tight_layout()
plt.savefig(os.path.join(STATIC_DIR, "chart3_support_vs_churn.png"), dpi=150)
plt.close()

print("Generating Chart 4: Return Rate vs Churn...")
plt.figure(figsize=(7, 5))
sns.boxplot(data=rfm_df, x="churn_next_60d", y="return_rate_180d", palette=colors_churn)
plt.title("Hypothesis 3: High Product Return Rates correlate with Churn")
plt.xlabel("Churn Label")
plt.ylabel("Return Rate (Proportion of Orders Returned)")
plt.tight_layout()
plt.savefig(os.path.join(STATIC_DIR, "chart4_return_rate_vs_churn.png"), dpi=150)
plt.close()

print("Generating Chart 5: Web Engagement & Cart Abandonment vs Churn...")
fig, axes = plt.subplots(1, 2, figsize=(13, 5))
# Average abandoned carts by Churn
sns.barplot(data=rfm_df, x="churn_next_60d", y="abandoned_carts_30d", ax=axes[0], palette=colors_churn, errorbar=None)
axes[0].set_title("Avg Abandoned Carts (Last 30 Days)")
axes[0].set_xlabel("Churn Label")
axes[0].set_ylabel("Abandoned Carts Count")
for p in axes[0].patches:
    axes[0].annotate(f"{p.get_height():.2f}", 
                    (p.get_x() + p.get_width() / 2., p.get_height() + 0.05),
                    ha='center', va='bottom', color='black', fontweight='bold')

# Sessions by Churn
sns.boxplot(data=rfm_df, x="churn_next_60d", y="sessions_30d", ax=axes[1], palette=colors_churn)
axes[1].set_title("Sessions Distribution (Last 30 Days)")
axes[1].set_xlabel("Churn Label")
axes[1].set_ylabel("Sessions Count")

plt.suptitle("Hypothesis 4: Abandoned Carts and Low Web Engagement indicate Churn Risk")
plt.tight_layout()
plt.savefig(os.path.join(STATIC_DIR, "chart5_engagement_vs_churn.png"), dpi=150)
plt.close()

print("Generating Chart 6: Loyalty & preferred category vs Churn...")
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
# Fill Loyalty Tier nulls with "Not Enrolled"
cust_labels_df['loyalty_tier_filled'] = cust_labels_df['loyalty_tier'].fillna('Not Enrolled')
sns.barplot(data=cust_labels_df, x="loyalty_tier_filled", y="churn_next_60d", ax=axes[0], palette="Purples_r", errorbar=None, order=['Platinum', 'Gold', 'Silver', 'Not Enrolled'])
axes[0].set_title("Churn Rate by Loyalty Tier")
axes[0].set_xlabel("Loyalty Tier")
axes[0].set_ylabel("Churn Rate")
for p in axes[0].patches:
    axes[0].annotate(f"{p.get_height()*100:.1f}%", 
                    (p.get_x() + p.get_width() / 2., p.get_height() + 0.01),
                    ha='center', va='bottom', color='black', fontweight='bold')

sns.barplot(data=cust_labels_df, x="preferred_category", y="churn_next_60d", ax=axes[1], palette="husl", errorbar=None)
axes[1].set_title("Churn Rate by Preferred Product Category")
axes[1].set_xlabel("Preferred Category")
axes[1].set_ylabel("Churn Rate")
plt.xticks(rotation=30)
for p in axes[1].patches:
    axes[1].annotate(f"{p.get_height()*100:.1f}%", 
                    (p.get_x() + p.get_width() / 2., p.get_height() + 0.01),
                    ha='center', va='bottom', color='black', fontweight='bold')

plt.suptitle("Hypothesis 5: Loyalty Enrollment mitigates Churn; Churn risk varies by Preferred Category")
plt.tight_layout()
plt.savefig(os.path.join(STATIC_DIR, "chart6_loyalty_category_vs_churn.png"), dpi=150)
plt.close()

print("All visual EDA charts generated successfully.")
