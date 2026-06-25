# 🛍️ Customer Behaviour & Retention Analysis
### Segmenting Customers with RFM Analysis to Identify Who to Retain, Grow, and Win Back

## 📋 Project Overview

A UK-based online gift retailer has a year of transaction data and a question every growing e-commerce business eventually has to face: **who are our best customers, and who is slipping away?**

This project answers that question end-to-end — cleaning messy real-world transactional data in Python, building an **RFM (Recency, Frequency, Monetary)** model to segment customers, validating the findings in SQL Server with proper relational design, and presenting the results in an interactive Power BI dashboard.

## 🧠 What is RFM Analysis?

RFM scores every customer on three simple dimensions:

- **Recency** — how many days since their last purchase? *(lower is better)*
- **Frequency** — how many separate orders have they placed? *(higher is better)*
- **Monetary** — how much have they spent in total? *(higher is better)*

Each customer is scored 1–5 on each dimension and combined into a segment — **Champions, Loyal Customers, Potential Loyalists, At Risk,** or **Lost**. Instead of treating every customer the same, this lets a business focus retention effort where it actually pays off.

---

## 📊 Dashboard Preview

![Executive Summary & Customer Deep Dive](Executive_Report_Screenshot.png)
![Product Performance & Win-Back Opportunities](Product_churn_analysis.png)

---

## 🛠️ Tools Used

| Tool | Role in This Project |
|---|---|
| **Python (Pandas)** | Cleaned 541,909 raw transaction rows; built the RFM scoring model from scratch |
| **SQL Server** | Validated the Python output; ran 11 business queries; modelled a proper one-to-many relationship (with PK/FK) between customers and transactions |
| **Power BI** | Built a 2-page interactive dashboard connecting live to SQL Server |

---

## 📈 Key Metrics

| Metric | Value |
|---|---|
| Customers Analysed | 4,334 |
| Total Revenue | £8,737,227.66 |
| Revenue from Champions (21.5% of customers) | 70.12% |
| One-Time Buyers | 34.73% (1,505 customers) |
| Revenue at Risk (At Risk + Lost segments) | £363,673.26 (4.16%) |

---

## 🔍 Key Findings & Insights

### Customer Segmentation
- 🏆 **Champions (930 customers, 21.5% of the base) generate 70.12% of total revenue** — a Champion is worth roughly **35x more** than a Lost customer in lifetime spend
- ✅ Champions + Loyal Customers (45% of customers) drive **86.5% of all revenue**
- 🚨 At Risk + Lost (30.3% of customers) contribute just **4.16% of revenue** — the real concern isn't revenue exposure, it's that nearly a third of the customer base is disengaging

### Retention Gap
- 🚨 **34.73% of customers never returned for a second purchase**, representing £626,605.90 in one-and-done revenue
- 📌 Customers who *do* return tend to place a second order within **~76 days** — a clear, actionable benchmark for when to trigger a re-engagement campaign
- ✅ 65.3% of customers did return for a second order, showing healthy habit formation once a customer clears that early window

### High-Value Win-Back Opportunity
- 💎 **23 customers** rank in the top 20% by historical spend but haven't built purchase consistency (1–3 orders each) — combined value of **~£192,000**
- ✅ **Zero high-value customers (top 20% by spend) have fully churned to "At Risk" or "Lost"** — there's currently no urgent VIP crisis, just a clear conversion opportunity

### Product & Geography Watch-Outs
- ⚠️ The single highest-revenue "product" (£168,470) came from **one customer's bulk order** of 80,995 units — not genuine market demand. Genuine best-sellers by order count: White Hanging Heart T-Light Holder (1,971 orders), Regency Cakestand 3 Tier (1,703 orders), Jumbo Bag Red Retrospot (1,600 orders)
- 🌍 United Kingdom = 90.4% of customers. **Germany and France** are the strongest, most reliable international markets — countries like EIRE show huge average spend per customer, but on only 3 customers, so the average is driven by one or two wholesale accounts, not a market trend

---

## 💡 Recommendations

1. **Protect the Champions first** — retention budget should weight heavily toward this group; losing a handful of Champions would hurt more than losing the entire Lost segment
2. **Target the 76-day window** — trigger a follow-up offer for first-time buyers approaching that mark, before they become permanent one-time buyers
3. **Run a personalised win-back campaign for the 23 high-value "almost loyal" customers** — proven spenders, just not yet a habit
4. **Don't over-read small international markets** — always check customer count before acting on an "average spend" figure

---

## 🧹 Data Cleaning Summary (Python)

| Issue Found | Rows Affected | Action Taken |
|---|---|---|
| Missing CustomerID (guest checkouts) | 135,080 | Removed — can't attribute to a customer |
| Cancelled orders (InvoiceNo starts with 'C') | 8,905 | Removed — not completed purchases |
| Zero/negative unit price | 40 | Removed — free/promotional items |
| Non-product codes (POST, M, C2, DOT, BANK CHARGES, D, PADS) | 1,547 | Removed — admin/shipping fees, not real purchases |
| Exact duplicate rows | 5,187 | Removed — confirmed system duplication |

**Result:** 541,909 raw rows → **391,150 verified transaction line items** (72.2% retained) across 4,334 customers.

---

## 📌 Data Source

[Online Retail Dataset](https://archive.ics.uci.edu/dataset/352/online+retail) — UCI Machine Learning Repository. Transactional data from a UK-based, non-store online retailer of all-occasion gifts, covering 01/12/2010 to 09/12/2011.
