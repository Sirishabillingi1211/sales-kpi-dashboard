# =============================================================================
# Sales KPI Dashboard
# Comprehensive Sales Performance Analysis & Business Insights
# =============================================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import warnings
import os

warnings.filterwarnings('ignore')
sns.set_theme(style='whitegrid', palette='muted')
plt.rcParams['figure.dpi'] = 120

os.makedirs('visuals', exist_ok=True)

# =============================================================================
# 1. LOAD DATA
# =============================================================================
df = pd.read_csv('data/sales_data.csv', parse_dates=['Date'])
print("Dataset loaded:", df.shape)
print(df.head(3))

# =============================================================================
# 2. DATA CLEANING
# =============================================================================
print("\n--- DATA CLEANING REPORT ---")
print(f"Missing values:\n{df.isnull().sum()[df.isnull().sum() > 0]}")
print(f"Duplicates: {df.duplicated().sum()}")
df.drop_duplicates(inplace=True)
df['Date'] = pd.to_datetime(df['Date'])
df['Month_Num'] = df['Date'].dt.month
print(f"Final shape: {df.shape}")
print("Data cleaning complete.")

# =============================================================================
# 3. KPI SUMMARY
# =============================================================================
total_revenue    = df['Revenue'].sum()
total_profit     = df['Profit'].sum()
total_orders     = df['OrderID'].nunique()
profit_margin    = (total_profit / total_revenue) * 100
avg_order_value  = df['Revenue'].mean()
total_units      = df['Quantity'].sum()

print("\n--- KEY KPIs ---")
print(f"Total Revenue      : ${total_revenue:,.2f}")
print(f"Total Profit       : ${total_profit:,.2f}")
print(f"Profit Margin      : {profit_margin:.1f}%")
print(f"Total Orders       : {total_orders:,}")
print(f"Avg Order Value    : ${avg_order_value:.2f}")
print(f"Total Units Sold   : {total_units:,}")

# =============================================================================
# 4. VISUALIZATIONS
# =============================================================================

COLORS = ['#2ecc71', '#3498db', '#e74c3c', '#f39c12', '#9b59b6',
          '#1abc9c', '#e67e22', '#34495e']

# --- 4.1 KPI Summary Cards ---
fig, axes = plt.subplots(2, 3, figsize=(14, 7))
fig.suptitle('Sales KPI Dashboard — Summary', fontsize=15, fontweight='bold', y=1.01)

kpis = [
    ('Total Revenue',    f'${total_revenue:,.0f}',   '#2ecc71'),
    ('Total Profit',     f'${total_profit:,.0f}',    '#3498db'),
    ('Profit Margin',    f'{profit_margin:.1f}%',    '#9b59b6'),
    ('Total Orders',     f'{total_orders:,}',        '#f39c12'),
    ('Avg Order Value',  f'${avg_order_value:.2f}',  '#e74c3c'),
    ('Units Sold',       f'{total_units:,}',         '#1abc9c'),
]

for ax, (title, value, color) in zip(axes.flat, kpis):
    ax.set_facecolor(color)
    ax.text(0.5, 0.6, value, ha='center', va='center', fontsize=20,
            fontweight='bold', color='white', transform=ax.transAxes)
    ax.text(0.5, 0.25, title, ha='center', va='center', fontsize=11,
            color='white', transform=ax.transAxes)
    ax.axis('off')

plt.tight_layout()
plt.savefig('visuals/01_kpi_summary.png', bbox_inches='tight')
plt.close()
print("Saved: visuals/01_kpi_summary.png")

# --- 4.2 Monthly Revenue & Profit Trend ---
monthly = df.groupby(['Year', 'Month_Num'])[['Revenue', 'Profit']].sum().reset_index()
monthly['Period'] = pd.to_datetime(monthly[['Year', 'Month_Num']].rename(
    columns={'Year': 'year', 'Month_Num': 'month'}).assign(day=1))
monthly = monthly.sort_values('Period')

fig, ax = plt.subplots(figsize=(14, 5))
ax.fill_between(monthly['Period'], monthly['Revenue'], alpha=0.3, color='#3498db')
ax.plot(monthly['Period'], monthly['Revenue'], color='#3498db', linewidth=2, label='Revenue')
ax.fill_between(monthly['Period'], monthly['Profit'], alpha=0.3, color='#2ecc71')
ax.plot(monthly['Period'], monthly['Profit'], color='#2ecc71', linewidth=2, label='Profit')
ax.set_title('Monthly Revenue & Profit Trend (2023-2024)', fontsize=13, fontweight='bold')
ax.set_ylabel('Amount ($)')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))
ax.legend()
plt.tight_layout()
plt.savefig('visuals/02_monthly_trend.png')
plt.close()
print("Saved: visuals/02_monthly_trend.png")

# --- 4.3 Revenue by Region ---
fig, axes = plt.subplots(1, 2, figsize=(13, 5))
fig.suptitle('Revenue & Profit by Region', fontsize=13, fontweight='bold')

region_rev = df.groupby('Region')[['Revenue', 'Profit']].sum().sort_values('Revenue', ascending=False)
region_rev.plot(kind='bar', ax=axes[0], color=['#3498db', '#2ecc71'],
                edgecolor='white', width=0.6)
axes[0].set_title('Revenue & Profit by Region')
axes[0].set_ylabel('Amount ($)')
axes[0].set_xlabel('')
axes[0].tick_params(axis='x', rotation=0)
axes[0].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))

region_margin = (df.groupby('Region')['Profit'].sum() /
                 df.groupby('Region')['Revenue'].sum() * 100).sort_values(ascending=False)
bars = axes[1].bar(region_margin.index, region_margin.values,
                   color=COLORS[:len(region_margin)], edgecolor='white', width=0.5)
axes[1].set_title('Profit Margin % by Region')
axes[1].set_ylabel('Profit Margin (%)')
for bar in bars:
    axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.2,
                 f'{bar.get_height():.1f}%', ha='center', fontweight='bold')
plt.tight_layout()
plt.savefig('visuals/03_revenue_by_region.png')
plt.close()
print("Saved: visuals/03_revenue_by_region.png")

# --- 4.4 Revenue by Category ---
fig, axes = plt.subplots(1, 2, figsize=(13, 5))
fig.suptitle('Sales Performance by Category', fontsize=13, fontweight='bold')

cat_rev = df.groupby('Category')['Revenue'].sum().sort_values(ascending=True)
axes[0].barh(cat_rev.index, cat_rev.values, color=COLORS[:len(cat_rev)], edgecolor='white')
axes[0].set_title('Revenue by Category')
axes[0].set_xlabel('Revenue ($)')
axes[0].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))
for i, v in enumerate(cat_rev.values):
    axes[0].text(v + 500, i, f'${v:,.0f}', va='center', fontsize=9)

cat_pct = (df.groupby('Category')['Revenue'].sum() /
           df['Revenue'].sum() * 100).sort_values(ascending=False)
axes[1].pie(cat_pct.values, labels=cat_pct.index, colors=COLORS[:len(cat_pct)],
            autopct='%1.1f%%', startangle=140, wedgeprops={'edgecolor': 'white'})
axes[1].set_title('Revenue Share by Category')
plt.tight_layout()
plt.savefig('visuals/04_revenue_by_category.png')
plt.close()
print("Saved: visuals/04_revenue_by_category.png")

# --- 4.5 Top Salesperson Performance ---
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle('Salesperson Performance', fontsize=13, fontweight='bold')

sp_rev = df.groupby('Salesperson')['Revenue'].sum().sort_values(ascending=True)
bars = axes[0].barh(sp_rev.index, sp_rev.values,
                    color='#3498db', edgecolor='white')
axes[0].set_title('Revenue by Salesperson')
axes[0].set_xlabel('Revenue ($)')
axes[0].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))
for bar in bars:
    axes[0].text(bar.get_width() + 500, bar.get_y() + bar.get_height()/2,
                 f'${bar.get_width():,.0f}', va='center', fontsize=8)

sp_orders = df.groupby('Salesperson')['OrderID'].nunique().sort_values(ascending=True)
axes[1].barh(sp_orders.index, sp_orders.values, color='#9b59b6', edgecolor='white')
axes[1].set_title('Orders by Salesperson')
axes[1].set_xlabel('Number of Orders')
plt.tight_layout()
plt.savefig('visuals/05_salesperson_performance.png')
plt.close()
print("Saved: visuals/05_salesperson_performance.png")

# --- 4.6 Quarterly Revenue Comparison ---
fig, ax = plt.subplots(figsize=(11, 5))
q_data = df.groupby(['Year', 'Quarter'])['Revenue'].sum().unstack('Year')
q_data.plot(kind='bar', ax=ax, color=['#3498db', '#e74c3c'],
            edgecolor='white', width=0.6)
ax.set_title('Quarterly Revenue: 2023 vs 2024', fontsize=13, fontweight='bold')
ax.set_ylabel('Revenue ($)')
ax.set_xlabel('Quarter')
ax.tick_params(axis='x', rotation=0)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))
ax.legend(title='Year')
plt.tight_layout()
plt.savefig('visuals/06_quarterly_comparison.png')
plt.close()
print("Saved: visuals/06_quarterly_comparison.png")

# --- 4.7 Sales Channel Analysis ---
fig, axes = plt.subplots(1, 2, figsize=(13, 5))
fig.suptitle('Sales Channel Analysis', fontsize=13, fontweight='bold')

ch_rev = df.groupby('Channel')['Revenue'].sum().sort_values(ascending=False)
bars = axes[0].bar(ch_rev.index, ch_rev.values,
                   color=['#2ecc71', '#3498db', '#f39c12'], edgecolor='white', width=0.5)
axes[0].set_title('Revenue by Channel')
axes[0].set_ylabel('Revenue ($)')
axes[0].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))
for bar in bars:
    axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 500,
                 f'${bar.get_height():,.0f}', ha='center', fontweight='bold', fontsize=9)

ch_margin = (df.groupby('Channel')['Profit'].sum() /
             df.groupby('Channel')['Revenue'].sum() * 100)
axes[1].bar(ch_margin.index, ch_margin.values,
            color=['#2ecc71', '#3498db', '#f39c12'], edgecolor='white', width=0.5)
axes[1].set_title('Profit Margin % by Channel')
axes[1].set_ylabel('Profit Margin (%)')
for i, v in enumerate(ch_margin.values):
    axes[1].text(i, v + 0.2, f'{v:.1f}%', ha='center', fontweight='bold')
plt.tight_layout()
plt.savefig('visuals/07_channel_analysis.png')
plt.close()
print("Saved: visuals/07_channel_analysis.png")

# --- 4.8 Revenue Heatmap (Month x Category) ---
fig, ax = plt.subplots(figsize=(13, 6))
pivot = df.pivot_table(values='Revenue', index='Category',
                       columns='Month_Num', aggfunc='sum')
pivot.columns = ['Jan','Feb','Mar','Apr','May','Jun',
                 'Jul','Aug','Sep','Oct','Nov','Dec']
sns.heatmap(pivot, annot=True, fmt=',.0f', cmap='YlGnBu',
            ax=ax, linewidths=0.5, annot_kws={'size': 8})
ax.set_title('Monthly Revenue Heatmap by Category', fontsize=13, fontweight='bold')
ax.set_xlabel('Month')
ax.set_ylabel('Category')
plt.tight_layout()
plt.savefig('visuals/08_revenue_heatmap.png')
plt.close()
print("Saved: visuals/08_revenue_heatmap.png")

# --- 4.9 Discount Impact on Profit ---
fig, axes = plt.subplots(1, 2, figsize=(13, 5))
fig.suptitle('Discount Impact Analysis', fontsize=13, fontweight='bold')

disc_profit = df.groupby('Discount')[['Revenue', 'Profit']].mean().reset_index()
axes[0].plot(disc_profit['Discount'], disc_profit['Revenue'],
             marker='o', color='#3498db', label='Avg Revenue')
axes[0].plot(disc_profit['Discount'], disc_profit['Profit'],
             marker='s', color='#e74c3c', label='Avg Profit')
axes[0].set_title('Avg Revenue & Profit by Discount Level')
axes[0].set_xlabel('Discount Rate')
axes[0].set_ylabel('Amount ($)')
axes[0].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{x*100:.0f}%'))
axes[0].legend()

disc_count = df['Discount'].value_counts().sort_index()
axes[1].bar([f'{int(d*100)}%' for d in disc_count.index],
            disc_count.values, color='#9b59b6', edgecolor='white', width=0.5)
axes[1].set_title('Orders by Discount Level')
axes[1].set_xlabel('Discount Rate')
axes[1].set_ylabel('Number of Orders')
plt.tight_layout()
plt.savefig('visuals/09_discount_impact.png')
plt.close()
print("Saved: visuals/09_discount_impact.png")

print("\nAll 9 visualizations saved to 'visuals/' folder.")

# =============================================================================
# 5. SEGMENT ANALYSIS
# =============================================================================
print("\n--- SEGMENT ANALYSIS ---")
seg = df.groupby('Segment').agg(
    Revenue=('Revenue', 'sum'),
    Profit=('Profit', 'sum'),
    Orders=('OrderID', 'nunique'),
    AvgOrderValue=('Revenue', 'mean')
).round(2)
seg['ProfitMargin%'] = (seg['Profit'] / seg['Revenue'] * 100).round(1)
print(seg)

# =============================================================================
# 6. TOP & BOTTOM PERFORMERS
# =============================================================================
print("\n--- TOP 3 CATEGORIES BY REVENUE ---")
print(df.groupby('Category')['Revenue'].sum().sort_values(ascending=False).head(3))

print("\n--- TOP 3 SALESPEOPLE BY PROFIT ---")
print(df.groupby('Salesperson')['Profit'].sum().sort_values(ascending=False).head(3))

print("\n--- WORST PERFORMING REGION ---")
region_perf = df.groupby('Region')['Profit'].sum().sort_values()
print(region_perf)

# =============================================================================
# 7. BUSINESS INSIGHTS & RECOMMENDATIONS
# =============================================================================
insights = """
--- BUSINESS INSIGHTS & RECOMMENDATIONS ---

1. REVENUE GROWTH
   Track monthly revenue vs targets. Focus marketing spend
   in Q3/Q4 where seasonal spikes are highest.

2. PROFIT MARGIN OPTIMIZATION
   Reduce discounts above 15% - they significantly erode
   profit without proportional volume increase.

3. TOP CATEGORY FOCUS
   Double down on top 2 revenue categories with upsell
   campaigns and bundling strategies.

4. REGIONAL STRATEGY
   Lowest-performing regions need localized campaigns,
   pricing adjustments, or additional sales headcount.

5. SALESPERSON COACHING
   Bottom 3 salespeople by revenue should receive targeted
   coaching and mentoring from top performers.

6. CHANNEL OPTIMIZATION
   Identify highest-margin channel and shift ad spend
   to maximize profitability per order.

7. CORPORATE SEGMENT
   Corporate segment typically has higher order values.
   Prioritize account management and loyalty programs.
"""
print(insights)

print("=" * 60)
print("ANALYSIS COMPLETE - Check 'visuals/' for all charts.")
print("=" * 60)
