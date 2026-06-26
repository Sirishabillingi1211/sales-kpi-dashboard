# Sales KPI Dashboard
> **Comprehensive Sales Performance Analysis & Business Insights**

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue)](https://python.org)
[![Pandas](https://img.shields.io/badge/Pandas-2.0-green)](https://pandas.pydata.org)
[![Seaborn](https://img.shields.io/badge/Seaborn-0.12-orange)](https://seaborn.pydata.org)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-3.7-red)](https://matplotlib.org)

---

## Project Overview

This project builds a complete Sales KPI Dashboard using Python to analyze sales performance across regions, categories, sales channels, and individual salespeople. It covers 2 years of sales data (2023-2024) and delivers actionable business insights.

---

## Project Structure

```
sales-kpi-dashboard/
│
├── data/
│   ├── generate_data.py              # Script to generate the dataset
│   └── sales_data.csv                # Generated sales dataset (2000 records)
│
├── notebooks/
│   └── sales_kpi_dashboard.ipynb     # Jupyter Notebook (full analysis)
│
├── visuals/
│   ├── 01_kpi_summary.png
│   ├── 02_monthly_trend.png
│   ├── 03_revenue_by_region.png
│   ├── 04_revenue_by_category.png
│   ├── 05_salesperson_performance.png
│   ├── 06_quarterly_comparison.png
│   ├── 07_channel_analysis.png
│   ├── 08_revenue_heatmap.png
│   └── 09_discount_impact.png
│
├── analysis.py                       # Standalone Python script
└── README.md
```

---

## Dataset Description

| Column | Description |
|--------|-------------|
| `OrderID` | Unique order identifier |
| `Date` | Order date (2023-2024) |
| `Region` | North / South / East / West |
| `Category` | Electronics / Furniture / Clothing / Sports / Groceries |
| `Segment` | Consumer / Corporate / Home Office |
| `Salesperson` | Name of the sales representative |
| `Channel` | Online / Retail / Wholesale |
| `UnitPrice` | Price per unit ($) |
| `Quantity` | Number of units sold |
| `Discount` | Discount rate applied (0–20%) |
| `Revenue` | Total revenue after discount |
| `Cost` | Cost of goods sold |
| `Profit` | Revenue minus Cost |
| `Quarter` | Q1 / Q2 / Q3 / Q4 |
| `Year` | 2023 or 2024 |

- **Total Records:** 2,000
- **Features:** 16 columns
- **Period:** January 2023 — December 2024

---

## Tools & Technologies

| Tool | Purpose |
|------|---------|
| Python 3.9+ | Core language |
| Pandas | Data manipulation and aggregation |
| NumPy | Numerical operations |
| Matplotlib | Charts and KPI cards |
| Seaborn | Heatmaps and statistical plots |
| Jupyter Notebook | Interactive analysis environment |

---

## KPI Metrics Tracked

| KPI | Description |
|-----|-------------|
| Total Revenue | Sum of all sales revenue |
| Total Profit | Revenue minus cost |
| Profit Margin % | Profit / Revenue * 100 |
| Total Orders | Unique order count |
| Avg Order Value | Mean revenue per order |
| Units Sold | Total quantity sold |

---

## Visualizations

| # | Chart | Insight |
|---|-------|---------|
| 1 | KPI Summary Cards | At-a-glance view of all 6 key metrics |
| 2 | Monthly Revenue & Profit Trend | Seasonal patterns over 24 months |
| 3 | Revenue by Region | Best and worst performing regions |
| 4 | Revenue by Category | Top categories by revenue share |
| 5 | Salesperson Performance | Revenue and orders per rep |
| 6 | Quarterly Comparison | 2023 vs 2024 Q1-Q4 revenue |
| 7 | Channel Analysis | Revenue and margin by sales channel |
| 8 | Revenue Heatmap | Category x Month revenue matrix |
| 9 | Discount Impact | How discounts affect revenue and profit |

---

## Business Insights

1. **Discount Optimization** — Discounts above 15% significantly reduce profit without proportional volume gain.
2. **Top Category Focus** — Top 2 categories drive ~40% of total revenue — prioritize them.
3. **Regional Strategy** — Lowest-performing regions need localized campaigns or pricing adjustments.
4. **Salesperson Coaching** — Bottom performers should be mentored by top salespeople.
5. **Channel Investment** — Shift budget toward highest-margin channels.
6. **Seasonal Planning** — Q3/Q4 consistently outperform — plan inventory and campaigns accordingly.
7. **Corporate Segment** — Higher average order values — invest in dedicated account management.

---

## Conclusion

The Sales KPI Dashboard reveals consistent revenue growth across 2023-2024 with clear optimization opportunities in **discount management**, **channel strategy**, and **regional performance**. Targeted interventions could improve overall profit margins by **5-8 percentage points**.

---

## How to Run

```bash
# Clone the repository
git clone https://github.com/Sirishabillingi1211/sales-kpi-dashboard.git
cd sales-kpi-dashboard

# Install dependencies
pip install pandas numpy matplotlib seaborn jupyter

# Generate the dataset
python data/generate_data.py

# Run the full analysis
python analysis.py

# Or open the notebook
jupyter notebook notebooks/sales_kpi_dashboard.ipynb
```

---

*Built as a Data Analyst portfolio project.*
