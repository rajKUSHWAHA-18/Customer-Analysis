"""
Professional E-Commerce Customer Data Analysis
Author: Data Analyst AI
Tool: Python (pandas, matplotlib, seaborn, scipy)
Dataset: ecommerce_customer_data_custom_ratios.csv
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import matplotlib.ticker as mticker
import seaborn as sns
import warnings
import os

warnings.filterwarnings('ignore')

# ─────────────────────────────────────────────
# CONFIG
# ─────────────────────────────────────────────
FILE_PATH = r'c:\Users\rajjj\Desktop\Internship\customer\ecommerce_customer_data_custom_ratios.csv'
OUTPUT_DIR = r'c:\Users\rajjj\Desktop\Internship\customer\analytics_output'
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Professional color palette
PALETTE = ['#4361EE', '#3A0CA3', '#7209B7', '#F72585', '#4CC9F0', '#4895EF', '#560BAD']
BG_COLOR = '#0F0F1A'
CARD_COLOR = '#1A1A2E'
TEXT_COLOR = '#E0E0E0'
ACCENT = '#4361EE'
GREEN = '#06D6A0'
RED = '#EF233C'

plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'font.size': 11,
    'axes.facecolor': CARD_COLOR,
    'figure.facecolor': BG_COLOR,
    'axes.edgecolor': '#2A2A4A',
    'axes.labelcolor': TEXT_COLOR,
    'xtick.color': TEXT_COLOR,
    'ytick.color': TEXT_COLOR,
    'text.color': TEXT_COLOR,
    'grid.color': '#2A2A4A',
    'grid.linestyle': '--',
    'grid.alpha': 0.5,
    'axes.spines.top': False,
    'axes.spines.right': False,
})

# ─────────────────────────────────────────────
# LOAD & PREPARE DATA
# ─────────────────────────────────────────────
print("📦 Loading dataset...")
df = pd.read_csv(FILE_PATH)

df['Purchase Date'] = pd.to_datetime(df['Purchase Date'])
df['Year'] = df['Purchase Date'].dt.year
df['Month'] = df['Purchase Date'].dt.month
df['Month_Name'] = df['Purchase Date'].dt.strftime('%b')
df['Quarter'] = df['Purchase Date'].dt.quarter

# Coerce returns to numeric
df['Returns'] = pd.to_numeric(df['Returns'], errors='coerce')

# Age groups
bins = [0, 24, 34, 44, 54, 64, 100]
labels = ['<25', '25–34', '35–44', '45–54', '55–64', '65+']
df['Age_Group'] = pd.cut(df['Customer Age'], bins=bins, labels=labels)

print(f"✅ Loaded {len(df):,} records | {df['Customer ID'].nunique():,} unique customers")

# ─────────────────────────────────────────────
# DATA QUALITY REPORT
# ─────────────────────────────────────────────
print("\n📋 DATA QUALITY REPORT")
print("=" * 50)
print(f"Total Records   : {len(df):,}")
print(f"Total Columns   : {len(df.columns)}")
print(f"Duplicate Rows  : {df.duplicated().sum():,}")
print(f"\nMissing Values:")
missing = df.isnull().sum()
missing = missing[missing > 0]
for col, cnt in missing.items():
    print(f"  {col:<30}: {cnt:,} ({cnt/len(df)*100:.2f}%)")

# ─────────────────────────────────────────────
# KPI SUMMARY
# ─────────────────────────────────────────────
total_revenue = df['Total Purchase Amount'].sum()
avg_basket = df['Total Purchase Amount'].mean()
total_orders = len(df)
unique_customers = df['Customer ID'].nunique()
return_rate = df['Returns'].mean() * 100
churn_rate = df.groupby('Customer ID')['Churn'].first().mean() * 100
avg_qty = df['Quantity'].mean()
top_category = df['Product Category'].value_counts().idxmax()

print("\n\n📊 KPI SUMMARY")
print("=" * 50)
print(f"Total Revenue        : ${total_revenue:,.0f}")
print(f"Total Orders         : {total_orders:,}")
print(f"Unique Customers     : {unique_customers:,}")
print(f"Avg Basket Size      : ${avg_basket:,.2f}")
print(f"Avg Quantity/Order   : {avg_qty:.2f}")
print(f"Return Rate          : {return_rate:.2f}%")
print(f"Churn Rate           : {churn_rate:.2f}%")
print(f"Top Category         : {top_category}")

# Save KPI to CSV
kpi_df = pd.DataFrame([{
    'Total Revenue': f"${total_revenue:,.0f}",
    'Total Orders': f"{total_orders:,}",
    'Unique Customers': f"{unique_customers:,}",
    'Avg Basket Size': f"${avg_basket:,.2f}",
    'Avg Qty Per Order': f"{avg_qty:.2f}",
    'Return Rate': f"{return_rate:.2f}%",
    'Churn Rate': f"{churn_rate:.2f}%",
    'Top Category': top_category
}])
kpi_df.to_csv(os.path.join(OUTPUT_DIR, 'kpi_summary.csv'), index=False)
print("\n✅ kpi_summary.csv saved")

# ─────────────────────────────────────────────
# CHART 1: KPI Dashboard Banner
# ─────────────────────────────────────────────
fig = plt.figure(figsize=(20, 4), facecolor=BG_COLOR)
fig.suptitle('E-Commerce KPI Dashboard', fontsize=22, fontweight='bold', color=TEXT_COLOR, y=0.95)

kpis = [
    ('💰 Total Revenue', f"${total_revenue/1e6:.1f}M", GREEN),
    ('🛒 Total Orders', f"{total_orders:,}", ACCENT),
    ('👥 Customers', f"{unique_customers:,}", ACCENT),
    ('🧺 Avg Basket', f"${avg_basket:,.0f}", ACCENT),
    ('↩️ Return Rate', f"{return_rate:.1f}%", RED),
    ('📉 Churn Rate', f"{churn_rate:.1f}%", RED),
    ('⭐ Top Category', top_category, GREEN),
]

for i, (label, value, color) in enumerate(kpis):
    ax = fig.add_subplot(1, len(kpis), i + 1)
    ax.set_facecolor(CARD_COLOR)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    ax.text(0.5, 0.65, value, ha='center', va='center', fontsize=18, fontweight='bold', color=color)
    ax.text(0.5, 0.25, label, ha='center', va='center', fontsize=10, color='#AAA')
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.add_patch(plt.Rectangle((0.02, 0.02), 0.96, 0.96,
                                linewidth=2, edgecolor=color, facecolor='none', alpha=0.4,
                                transform=ax.transAxes))

plt.tight_layout(rect=[0, 0, 1, 0.9])
plt.savefig(os.path.join(OUTPUT_DIR, 'chart1_kpi_banner.png'), dpi=150, bbox_inches='tight', facecolor=BG_COLOR)
plt.close()
print("✅ Chart 1: KPI Banner saved")

# ─────────────────────────────────────────────
# CHART 2: Top Categories by Revenue & Volume
# ─────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(16, 6), facecolor=BG_COLOR)
fig.suptitle('Product Category Performance', fontsize=18, fontweight='bold', color=TEXT_COLOR, y=1.02)

cat_revenue = df.groupby('Product Category')['Total Purchase Amount'].sum().sort_values(ascending=False)
cat_volume = df['Product Category'].value_counts()

# Revenue
bars = axes[0].barh(cat_revenue.index[::-1], cat_revenue.values[::-1] / 1e6,
                    color=PALETTE[:len(cat_revenue)], edgecolor='none', height=0.6)
axes[0].set_xlabel('Revenue ($M)', color=TEXT_COLOR)
axes[0].set_title('Revenue by Category', color=TEXT_COLOR, fontweight='bold', pad=15)
axes[0].grid(axis='x', alpha=0.3)
for bar, val in zip(bars, cat_revenue.values[::-1]):
    axes[0].text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2,
                 f'${val/1e6:.1f}M', va='center', color=TEXT_COLOR, fontsize=10, fontweight='bold')

# Volume
bars2 = axes[1].barh(cat_volume.index[::-1], cat_volume.values[::-1],
                     color=PALETTE[:len(cat_volume)], edgecolor='none', height=0.6)
axes[1].set_xlabel('Number of Orders', color=TEXT_COLOR)
axes[1].set_title('Order Volume by Category', color=TEXT_COLOR, fontweight='bold', pad=15)
axes[1].grid(axis='x', alpha=0.3)
for bar, val in zip(bars2, cat_volume.values[::-1]):
    axes[1].text(bar.get_width() + 200, bar.get_y() + bar.get_height()/2,
                 f'{val:,}', va='center', color=TEXT_COLOR, fontsize=10, fontweight='bold')

plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'chart2_category_performance.png'), dpi=150, bbox_inches='tight', facecolor=BG_COLOR)
plt.close()
print("✅ Chart 2: Category Performance saved")

# ─────────────────────────────────────────────
# CHART 3: Monthly Sales Trend
# ─────────────────────────────────────────────
month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
monthly = df.groupby('Month').agg(
    Revenue=('Total Purchase Amount', 'sum'),
    Orders=('Total Purchase Amount', 'count')
).reset_index()
monthly['Month_Name'] = monthly['Month'].apply(lambda x: month_order[x-1])

fig, ax1 = plt.subplots(figsize=(16, 6), facecolor=BG_COLOR)
ax1.set_facecolor(CARD_COLOR)
ax2 = ax1.twinx()

ax1.fill_between(monthly['Month_Name'], monthly['Revenue'] / 1e6, alpha=0.25, color=ACCENT)
ax1.plot(monthly['Month_Name'], monthly['Revenue'] / 1e6, color=ACCENT, linewidth=3, marker='o', markersize=8, label='Revenue ($M)')

ax2.plot(monthly['Month_Name'], monthly['Orders'], color='#F72585', linewidth=2.5,
         marker='D', markersize=7, linestyle='--', label='# Orders')

ax1.set_xlabel('Month', color=TEXT_COLOR)
ax1.set_ylabel('Revenue ($M)', color=ACCENT)
ax2.set_ylabel('Number of Orders', color='#F72585')
ax1.tick_params(axis='y', labelcolor=ACCENT)
ax2.tick_params(axis='y', labelcolor='#F72585')
ax2.spines['right'].set_visible(True)
ax2.spines['right'].set_color('#F72585')

lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc='lower left',
           facecolor=CARD_COLOR, edgecolor='#444', labelcolor=TEXT_COLOR)

fig.suptitle('Monthly Sales Trend (Revenue & Order Volume)', fontsize=16, fontweight='bold', color=TEXT_COLOR)
ax1.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'chart3_monthly_trend.png'), dpi=150, bbox_inches='tight', facecolor=BG_COLOR)
plt.close()
print("✅ Chart 3: Monthly Trend saved")

# ─────────────────────────────────────────────
# CHART 4: Correlation Heatmap
# ─────────────────────────────────────────────
numeric_cols = df[['Product Price', 'Quantity', 'Total Purchase Amount', 'Customer Age', 'Returns', 'Churn']].copy()
numeric_cols['Returns'] = pd.to_numeric(numeric_cols['Returns'], errors='coerce')
corr_matrix = numeric_cols.corr()

fig, ax = plt.subplots(figsize=(10, 7), facecolor=BG_COLOR)
ax.set_facecolor(CARD_COLOR)
mask = np.triu(np.ones_like(corr_matrix, dtype=bool))
cmap = sns.diverging_palette(240, 10, as_cmap=True)
sns.heatmap(corr_matrix, annot=True, fmt=".3f", cmap=cmap, center=0,
            mask=mask, ax=ax, linewidths=0.5, linecolor='#333',
            annot_kws={"size": 12, "weight": "bold"},
            cbar_kws={'shrink': 0.8})
ax.set_title('Feature Correlation Heatmap', fontsize=16, fontweight='bold', color=TEXT_COLOR, pad=20)
plt.setp(ax.get_xticklabels(), rotation=30, ha='right', color=TEXT_COLOR)
plt.setp(ax.get_yticklabels(), rotation=0, color=TEXT_COLOR)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'chart4_correlation_heatmap.png'), dpi=150, bbox_inches='tight', facecolor=BG_COLOR)
plt.close()
print("✅ Chart 4: Correlation Heatmap saved")

# ─────────────────────────────────────────────
# CHART 5: Age Group Analysis
# ─────────────────────────────────────────────
age_stats = df.groupby('Age_Group', observed=True).agg(
    Avg_Amount=('Total Purchase Amount', 'mean'),
    Total_Revenue=('Total Purchase Amount', 'sum'),
    Order_Count=('Total Purchase Amount', 'count')
).reset_index()

fig, axes = plt.subplots(1, 2, figsize=(16, 6), facecolor=BG_COLOR)
fig.suptitle('Customer Age Group Analysis', fontsize=18, fontweight='bold', color=TEXT_COLOR, y=1.02)

# Avg amount
bars = axes[0].bar(age_stats['Age_Group'].astype(str), age_stats['Avg_Amount'],
                   color=PALETTE[:len(age_stats)], edgecolor='none', width=0.6)
axes[0].set_ylabel('Avg Purchase Amount ($)', color=TEXT_COLOR)
axes[0].set_title('Average Basket Size by Age Group', color=TEXT_COLOR, fontweight='bold', pad=15)
axes[0].grid(axis='y', alpha=0.3)
for bar, val in zip(bars, age_stats['Avg_Amount']):
    axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 10,
                 f'${val:,.0f}', ha='center', va='bottom', fontsize=10, fontweight='bold', color=TEXT_COLOR)

# Revenue by age
bars2 = axes[1].bar(age_stats['Age_Group'].astype(str), age_stats['Total_Revenue'] / 1e6,
                    color=PALETTE[:len(age_stats)], edgecolor='none', width=0.6)
axes[1].set_ylabel('Total Revenue ($M)', color=TEXT_COLOR)
axes[1].set_title('Total Revenue by Age Group', color=TEXT_COLOR, fontweight='bold', pad=15)
axes[1].grid(axis='y', alpha=0.3)
for bar, val in zip(bars2, age_stats['Total_Revenue']):
    axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                 f'${val/1e6:.1f}M', ha='center', va='bottom', fontsize=10, fontweight='bold', color=TEXT_COLOR)

plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'chart5_age_analysis.png'), dpi=150, bbox_inches='tight', facecolor=BG_COLOR)
plt.close()
print("✅ Chart 5: Age Group Analysis saved")

# ─────────────────────────────────────────────
# CHART 6: Returns by Category
# ─────────────────────────────────────────────
returns_cat = df.groupby('Product Category').agg(
    Total=('Returns', 'count'),
    Returned=('Returns', lambda x: (x == 1).sum())
).reset_index()
returns_cat['Not_Returned'] = returns_cat['Total'] - returns_cat['Returned']
returns_cat['Return_Rate'] = (returns_cat['Returned'] / returns_cat['Total'] * 100).round(1)
returns_cat = returns_cat.sort_values('Return_Rate', ascending=False)

fig, axes = plt.subplots(1, 2, figsize=(16, 6), facecolor=BG_COLOR)
fig.suptitle('Returns Analysis', fontsize=18, fontweight='bold', color=TEXT_COLOR, y=1.02)

# Stacked bar
axes[0].bar(returns_cat['Product Category'], returns_cat['Returned'],
            label='Returned', color=RED, alpha=0.85, width=0.5)
axes[0].bar(returns_cat['Product Category'], returns_cat['Not_Returned'],
            bottom=returns_cat['Returned'], label='Not Returned', color=GREEN, alpha=0.85, width=0.5)
axes[0].set_ylabel('Number of Orders', color=TEXT_COLOR)
axes[0].set_title('Returns vs Non-Returns by Category', color=TEXT_COLOR, fontweight='bold', pad=15)
axes[0].legend(facecolor=CARD_COLOR, edgecolor='#444', labelcolor=TEXT_COLOR)
axes[0].grid(axis='y', alpha=0.3)

# Return rate bar
bars = axes[1].bar(returns_cat['Product Category'], returns_cat['Return_Rate'],
                   color=[RED if r > 40 else ACCENT for r in returns_cat['Return_Rate']],
                   edgecolor='none', width=0.5)
axes[1].axhline(y=returns_cat['Return_Rate'].mean(), color='#FFD166', linestyle='--', linewidth=2,
                label=f"Avg {returns_cat['Return_Rate'].mean():.1f}%")
axes[1].set_ylabel('Return Rate (%)', color=TEXT_COLOR)
axes[1].set_title('Return Rate by Category', color=TEXT_COLOR, fontweight='bold', pad=15)
axes[1].legend(facecolor=CARD_COLOR, edgecolor='#444', labelcolor=TEXT_COLOR)
axes[1].grid(axis='y', alpha=0.3)
for bar, val in zip(bars, returns_cat['Return_Rate']):
    axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
                 f'{val}%', ha='center', va='bottom', fontsize=11, fontweight='bold', color=TEXT_COLOR)

plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'chart6_returns_analysis.png'), dpi=150, bbox_inches='tight', facecolor=BG_COLOR)
plt.close()
print("✅ Chart 6: Returns Analysis saved")

# ─────────────────────────────────────────────
# CHART 7: Churn Analysis
# ─────────────────────────────────────────────
customer_level = df.groupby('Customer ID').agg(
    Churn=('Churn', 'first'),
    Age_Group=('Age_Group', 'first'),
    Payment_Method=('Payment Method', lambda x: x.mode()[0] if len(x) > 0 else 'Unknown'),
    Total_Spend=('Total Purchase Amount', 'sum'),
    Orders=('Total Purchase Amount', 'count'),
    Returns=('Returns', lambda x: (x == 1).sum())
).reset_index()

fig, axes = plt.subplots(1, 3, figsize=(20, 6), facecolor=BG_COLOR)
fig.suptitle('Customer Churn Analysis', fontsize=18, fontweight='bold', color=TEXT_COLOR, y=1.02)

# Churn pie
churn_counts = customer_level['Churn'].value_counts()
labels_pie = ['Retained', 'Churned']
colors_pie = [GREEN, RED]
wedge_props = dict(width=0.6, edgecolor=BG_COLOR, linewidth=3)
axes[0].pie(churn_counts.values, labels=labels_pie, colors=colors_pie,
            autopct='%1.1f%%', startangle=90, wedgeprops=wedge_props,
            textprops={'color': TEXT_COLOR, 'fontsize': 13, 'fontweight': 'bold'},
            pctdistance=0.75)
axes[0].set_title('Overall Churn Rate', color=TEXT_COLOR, fontweight='bold', pad=15)

# Churn by age
churn_by_age = customer_level.groupby('Age_Group', observed=True)['Churn'].mean() * 100
bars = axes[1].bar(churn_by_age.index.astype(str), churn_by_age.values,
                   color=[RED if v > churn_rate else ACCENT for v in churn_by_age.values],
                   edgecolor='none', width=0.6)
axes[1].axhline(y=churn_rate, color='#FFD166', linestyle='--', linewidth=2, label=f'Avg {churn_rate:.1f}%')
axes[1].set_ylabel('Churn Rate (%)', color=TEXT_COLOR)
axes[1].set_title('Churn Rate by Age Group', color=TEXT_COLOR, fontweight='bold', pad=15)
axes[1].legend(facecolor=CARD_COLOR, edgecolor='#444', labelcolor=TEXT_COLOR)
axes[1].grid(axis='y', alpha=0.3)
for bar, val in zip(bars, churn_by_age.values):
    axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
                 f'{val:.1f}%', ha='center', va='bottom', fontsize=10, fontweight='bold', color=TEXT_COLOR)

# Churn by payment
churn_by_payment = customer_level.groupby('Payment_Method')['Churn'].mean() * 100
churn_by_payment = churn_by_payment.sort_values(ascending=True)
bars3 = axes[2].barh(churn_by_payment.index, churn_by_payment.values,
                     color=[RED if v > churn_rate else ACCENT for v in churn_by_payment.values],
                     edgecolor='none', height=0.5)
axes[2].axvline(x=churn_rate, color='#FFD166', linestyle='--', linewidth=2, label=f'Avg {churn_rate:.1f}%')
axes[2].set_xlabel('Churn Rate (%)', color=TEXT_COLOR)
axes[2].set_title('Churn Rate by Payment Method', color=TEXT_COLOR, fontweight='bold', pad=15)
axes[2].legend(facecolor=CARD_COLOR, edgecolor='#444', labelcolor=TEXT_COLOR)
axes[2].grid(axis='x', alpha=0.3)
for bar, val in zip(bars3, churn_by_payment.values):
    axes[2].text(val + 0.3, bar.get_y() + bar.get_height()/2,
                 f'{val:.1f}%', va='center', fontsize=10, fontweight='bold', color=TEXT_COLOR)

plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'chart7_churn_analysis.png'), dpi=150, bbox_inches='tight', facecolor=BG_COLOR)
plt.close()
print("✅ Chart 7: Churn Analysis saved")

# ─────────────────────────────────────────────
# CHART 8: Payment Method Breakdown
# ─────────────────────────────────────────────
payment_revenue = df.groupby('Payment Method')['Total Purchase Amount'].sum().sort_values(ascending=False)
payment_volume = df['Payment Method'].value_counts()

fig, axes = plt.subplots(1, 2, figsize=(14, 6), facecolor=BG_COLOR)
fig.suptitle('Payment Method Analysis', fontsize=18, fontweight='bold', color=TEXT_COLOR, y=1.02)

# Revenue donut
wedge_props = dict(width=0.55, edgecolor=BG_COLOR, linewidth=3)
axes[0].pie(payment_revenue.values, labels=payment_revenue.index, colors=PALETTE[:len(payment_revenue)],
            autopct='%1.1f%%', startangle=90, wedgeprops=wedge_props,
            textprops={'color': TEXT_COLOR, 'fontsize': 11, 'fontweight': 'bold'},
            pctdistance=0.78)
axes[0].set_title('Revenue Share by Payment Method', color=TEXT_COLOR, fontweight='bold', pad=15)

# Volume bar
bars = axes[1].bar(payment_volume.index, payment_volume.values,
                   color=PALETTE[:len(payment_volume)], edgecolor='none', width=0.6)
axes[1].set_ylabel('Number of Orders', color=TEXT_COLOR)
axes[1].set_title('Order Volume by Payment Method', color=TEXT_COLOR, fontweight='bold', pad=15)
axes[1].grid(axis='y', alpha=0.3)
for bar, val in zip(bars, payment_volume.values):
    axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 100,
                 f'{val:,}', ha='center', va='bottom', fontsize=10, fontweight='bold', color=TEXT_COLOR)

plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'chart8_payment_analysis.png'), dpi=150, bbox_inches='tight', facecolor=BG_COLOR)
plt.close()
print("✅ Chart 8: Payment Method Analysis saved")

# ─────────────────────────────────────────────
# CHART 9: Purchase Amount Distribution
# ─────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(16, 6), facecolor=BG_COLOR)
fig.suptitle('Purchase Amount Distribution', fontsize=18, fontweight='bold', color=TEXT_COLOR, y=1.02)

# Histogram
axes[0].hist(df['Total Purchase Amount'], bins=50, color=ACCENT, alpha=0.8, edgecolor='none')
axes[0].axvline(df['Total Purchase Amount'].mean(), color='#FFD166', linewidth=2,
                linestyle='--', label=f"Mean: ${df['Total Purchase Amount'].mean():,.0f}")
axes[0].axvline(df['Total Purchase Amount'].median(), color=GREEN, linewidth=2,
                linestyle='--', label=f"Median: ${df['Total Purchase Amount'].median():,.0f}")
axes[0].set_xlabel('Total Purchase Amount ($)', color=TEXT_COLOR)
axes[0].set_ylabel('Frequency', color=TEXT_COLOR)
axes[0].set_title('Distribution of Purchase Amounts', color=TEXT_COLOR, fontweight='bold', pad=15)
axes[0].legend(facecolor=CARD_COLOR, edgecolor='#444', labelcolor=TEXT_COLOR)
axes[0].grid(axis='y', alpha=0.3)

# Box plots by category
cat_data = [df[df['Product Category'] == cat]['Total Purchase Amount'].values
            for cat in df['Product Category'].unique()]
cat_names = df['Product Category'].unique()
bp = axes[1].boxplot(cat_data, tick_labels=cat_names, patch_artist=True,
                     medianprops=dict(color=TEXT_COLOR, linewidth=2),
                     whiskerprops=dict(color='#888'),
                     capprops=dict(color='#888'),
                     flierprops=dict(marker='.', color='#666', alpha=0.4, markersize=4))
for patch, color in zip(bp['boxes'], PALETTE):
    patch.set_facecolor(color)
    patch.set_alpha(0.7)
axes[1].set_xlabel('Product Category', color=TEXT_COLOR)
axes[1].set_ylabel('Total Purchase Amount ($)', color=TEXT_COLOR)
axes[1].set_title('Purchase Amount by Category (Box Plot)', color=TEXT_COLOR, fontweight='bold', pad=15)
axes[1].grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'chart9_purchase_distribution.png'), dpi=150, bbox_inches='tight', facecolor=BG_COLOR)
plt.close()
print("✅ Chart 9: Purchase Distribution saved")

# ─────────────────────────────────────────────
# CHART 10: Customer Segmentation (CLV Segments)
# ─────────────────────────────────────────────
clv = df.groupby('Customer ID').agg(
    Total_Spend=('Total Purchase Amount', 'sum'),
    Num_Orders=('Total Purchase Amount', 'count'),
    Avg_Order=('Total Purchase Amount', 'mean'),
    Churn=('Churn', 'first'),
    Returns=('Returns', lambda x: (x==1).sum())
).reset_index()

# CLV Segment
clv['CLV_Segment'] = pd.qcut(clv['Total_Spend'], q=4,
                              labels=['Low Value', 'Mid Value', 'High Value', 'VIP'])

fig, axes = plt.subplots(1, 2, figsize=(16, 6), facecolor=BG_COLOR)
fig.suptitle('Customer Segmentation (CLV-Based)', fontsize=18, fontweight='bold', color=TEXT_COLOR, y=1.02)

# Segment distribution
seg_counts = clv['CLV_Segment'].value_counts()
bars = axes[0].bar(seg_counts.index.astype(str), seg_counts.values,
                   color=['#4CC9F0', ACCENT, '#7209B7', '#F72585'], edgecolor='none', width=0.6)
axes[0].set_ylabel('Number of Customers', color=TEXT_COLOR)
axes[0].set_title('Customer Count by CLV Segment', color=TEXT_COLOR, fontweight='bold', pad=15)
axes[0].grid(axis='y', alpha=0.3)
for bar, val in zip(bars, seg_counts.values):
    axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 3,
                 f'{val:,}', ha='center', va='bottom', fontsize=11, fontweight='bold', color=TEXT_COLOR)

# Avg spend by segment
seg_avg = clv.groupby('CLV_Segment', observed=True)['Total_Spend'].mean()
bars2 = axes[1].bar(seg_avg.index.astype(str), seg_avg.values / 1e3,
                    color=['#4CC9F0', ACCENT, '#7209B7', '#F72585'], edgecolor='none', width=0.6)
axes[1].set_ylabel('Avg Total Spend ($K)', color=TEXT_COLOR)
axes[1].set_title('Avg Customer Lifetime Value by Segment', color=TEXT_COLOR, fontweight='bold', pad=15)
axes[1].grid(axis='y', alpha=0.3)
for bar, val in zip(bars2, seg_avg.values):
    axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05,
                 f'${val/1e3:.1f}K', ha='center', va='bottom', fontsize=11, fontweight='bold', color=TEXT_COLOR)

plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'chart10_clv_segments.png'), dpi=150, bbox_inches='tight', facecolor=BG_COLOR)
plt.close()
print("✅ Chart 10: CLV Segments saved")

print(f"\n\n🎉 ALL CHARTS SAVED TO: {OUTPUT_DIR}")
print("Files generated:")
for f in sorted(os.listdir(OUTPUT_DIR)):
    size = os.path.getsize(os.path.join(OUTPUT_DIR, f))
    print(f"  ✅ {f} ({size/1024:.1f} KB)")
