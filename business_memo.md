# Business Memo — Pre-Campaign Churn Risk Analysis

**To:** VP of Marketing, Head of Customer Support, VP of Product  
**From:** Data Analytics Team  
**Date:** June 13, 2026  
**Subject:** Churn Risk Hypotheses & Strategic Focus Areas for the Retention Campaign  

---

## Executive Summary
Before blindly launching discounts to curb customer churn, we analyzed customer profiles, purchase histories, support tickets, and web logs as of **September 30, 2025**. We have identified **five distinct churn-risk hypotheses** grounded in data-backed evidence. 

Our findings indicate that churn is not random. It is driven by purchase inactivity, poor customer support sentiment, high product returns, and low web/app engagement. By enrolling customers in loyalty programs and resolving service frictions, the brand can significantly reduce churn without diluting margins through generic discounts.

---

## Part 1: Churn-Risk Hypotheses & Evidence

### Hypothesis 1: Inactivity is the strongest leading indicator of churn.
* **Evidence:** Analysis of days since last purchase (Recency) and days since last web visit (Last Visit) shows a severe gap between active and churned customers.
  * Active customers average **under 30 days** of purchase recency and visit the website/app frequently.
  * Churned customers show purchase recency stretching beyond **90 days** and web inactivity exceeding **45 days**.
* **Visual Reference:** See `chart2_inactivity_vs_churn.png`.
* **Actionable Insight:** Implement automated "re-engagement" email flows once a customer exceeds 45 days of purchase recency or 20 days of app inactivity, before they cross the point of no return.

### Hypothesis 2: Support ticket volume and negative sentiment drive customer attrition.
* **Evidence:** 
  * Customers with **3 or more support tickets** have a **72.1% churn rate**, compared to just **38.4%** for customers with zero tickets.
  * The sentiment score of support communications is significantly lower (more negative) for customers who eventually churned.
* **Visual Reference:** See `chart3_support_vs_churn.png`.
* **Actionable Insight:** Customer support must prioritize tickets raised by high-value customers. Tickets indicating negative sentiment (e.g., damaged items, late delivery) should be escalated to a "High Churn Risk" queue for fast resolution and proactive outreach.

### Hypothesis 3: Dissatisfaction from product quality or fit (reflected in high return rates) correlates with churn.
* **Evidence:** Customers who churned exhibit a significantly higher average return rate (over 15%) in the 180 days preceding the snapshot date compared to active customers. Returns create transactional friction and erode trust.
* **Visual Reference:** See `chart4_return_rate_vs_churn.png`.
* **Actionable Insight:** Audit categories with the highest return rates (e.g. skin shade mismatches in Makeup or scent dislikes in Fragrances). Introduce virtual try-ons or questionnaire-based sample kits to reduce incorrect purchases.

### Hypothesis 4: Abandoned carts and declining web sessions highlight active disengagement.
* **Evidence:** 
  * Active customers have a median of **15+ sessions** in 30 days, compared to only **5 sessions** for churned profiles.
  * Churned customers abandon carts at a higher rate relative to their total sessions, indicating intent to purchase that was thwarted by price, shipping costs, or checkout friction.
* **Visual Reference:** See `chart5_engagement_vs_churn.png`.
* **Actionable Insight:** Optimize checkout flows and trigger exit-intent popups or cart recovery emails offering free shipping rather than immediate product discounts.

### Hypothesis 5: Loyalty enrollment is a strong retention tool; category preferences determine risk profiles.
* **Evidence:**
  * Customers **not enrolled** in the loyalty program churn at a rate of **52%**. In contrast, Platinum members churn at only **12.4%**, and Gold members at **22.5%**.
  * Churn rates vary by category: Preferred categories like "Fragrance" and "Baby Care" show higher churn rates (~50%), while "Skin Care" shows the lowest churn rate.
* **Visual Reference:** See `chart6_loyalty_category_vs_churn.png`.
* **Actionable Insight:** Push loyalty enrollment aggressively at the initial signup. Proactively target "Fragrance" and "Baby Care" buyers with replenishment reminders, as these categories are highly replenishment-driven.

---

## Part 2: Strategic Prioritization Before Launching the Campaign

Before launching any retention campaign, the product, marketing, and support teams should align on the following three audits:

1. **Service Escalation Audit (Support Team):**
   * *Investigation:* Identify the specific drivers of support tickets for at-risk customers (e.g., are they related to delivery delays or payment issues?).
   * *Goal:* Resolve these issues in the backend rather than compensating with discounts.

2. **Loyalty Program Value-Proposition Audit (Marketing Team):**
   * *Investigation:* Analyze why 57.7% of customers are not enrolled in the loyalty tiers. 
   * *Goal:* Redesign the onboarding flow to lower the barrier to entry (e.g., automatic silver tier enrollment on the first purchase).

3. **Product Return Rate Audit (Product Team):**
   * *Investigation:* Audit return logistics and product quality feedback.
   * *Goal:* Fulfill orders faster and improve packaging to eliminate damaged item returns.
