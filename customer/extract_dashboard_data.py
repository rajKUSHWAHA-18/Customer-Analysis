import pandas as pd
import json
import numpy as np

df = pd.read_csv(r'c:\Users\rajjj\Desktop\Internship\customer\ecommerce_customer_data_custom_ratios.csv')
df['Purchase Date'] = pd.to_datetime(df['Purchase Date'])
df['Year'] = df['Purchase Date'].dt.year.astype(str)
df['Month'] = df['Purchase Date'].dt.month
df['Quarter'] = 'Q' + df['Purchase Date'].dt.quarter.astype(str)

bins = [0, 24, 34, 44, 54, 64, 200]
labels = ['<25', '25-34', '35-44', '45-54', '55-64', '65+']
df['Age_Group'] = pd.cut(df['Customer Age'], bins=bins, labels=labels)

summary = {
    'total_records': int(len(df)),
    'total_revenue': int(df['Total Purchase Amount'].sum()),
    'avg_order': float(df['Total Purchase Amount'].mean()),
    'return_rate': float(df['Returns'].mean() * 100),
    'churn_rate': float(df.drop_duplicates('Customer ID')['Churn'].mean() * 100),
    'unique_customers': int(df['Customer ID'].nunique()),
    'years': sorted(df['Year'].unique().tolist()),
    'categories': sorted(df['Product Category'].unique().tolist()),
    'payments': sorted(df['Payment Method'].unique().tolist()),
    'genders': sorted(df['Gender'].unique().tolist()),
}

rev_by_month_year = df.groupby(['Year', 'Month'])['Total Purchase Amount'].sum().reset_index()
rev_by_month_year.columns = ['year', 'month', 'revenue']
summary['revenue_by_month'] = rev_by_month_year.to_dict('records')

cat_rev = df.groupby('Product Category').agg(
    revenue=('Total Purchase Amount', 'sum'),
    orders=('Customer ID', 'count'),
    returns=('Returns', 'sum')
).reset_index()
summary['category_data'] = cat_rev.rename(columns={'Product Category': 'category'}).to_dict('records')

pay_rev = df.groupby('Payment Method').agg(
    revenue=('Total Purchase Amount', 'sum'),
    orders=('Customer ID', 'count')
).reset_index()
summary['payment_data'] = pay_rev.rename(columns={'Payment Method': 'payment'}).to_dict('records')

gender_rev = df.groupby('Gender').agg(
    revenue=('Total Purchase Amount', 'sum'),
    orders=('Customer ID', 'count')
).reset_index()
summary['gender_data'] = gender_rev.rename(columns={'Gender': 'gender'}).to_dict('records')

age_rev = df.groupby('Age_Group', observed=True).agg(
    revenue=('Total Purchase Amount', 'sum'),
    orders=('Customer ID', 'count')
).reset_index()
summary['age_data'] = age_rev.rename(columns={'Age_Group': 'age_group'}).to_dict('records')

qtr_rev = df.groupby(['Year', 'Quarter'])['Total Purchase Amount'].sum().reset_index()
qtr_rev.columns = ['year', 'quarter', 'revenue']
summary['quarterly_data'] = qtr_rev.to_dict('records')

churn_cat = df.groupby('Product Category')['Churn'].mean().reset_index()
churn_cat.columns = ['category', 'churn_rate']
churn_cat['churn_rate'] = churn_cat['churn_rate'] * 100
summary['churn_by_category'] = churn_cat.to_dict('records')

top_custs = df.groupby(['Customer ID', 'Customer Name']).agg(
    total_spend=('Total Purchase Amount', 'sum'),
    orders=('Customer ID', 'count'),
    churn=('Churn', 'first')
).reset_index()
top_custs = top_custs.sort_values('total_spend', ascending=False).head(20)
summary['top_customers'] = top_custs.rename(columns={'Customer ID': 'id', 'Customer Name': 'name'}).to_dict('records')

raw_sample = df.sort_values('Total Purchase Amount', ascending=False).head(500)[
    ['Customer ID', 'Customer Name', 'Purchase Date', 'Product Category',
     'Product Price', 'Quantity', 'Total Purchase Amount', 'Payment Method',
     'Customer Age', 'Gender', 'Returns', 'Churn', 'Year']
].copy()
raw_sample['Purchase Date'] = raw_sample['Purchase Date'].dt.strftime('%Y-%m-%d')
raw_sample.columns = [c.replace(' ', '_') for c in raw_sample.columns]
summary['raw_data'] = raw_sample.to_dict('records')

with open(r'c:\Users\rajjj\Desktop\Internship\customer\dashboard_data.json', 'w') as f:
    json.dump(summary, f)

print("Done! dashboard_data.json written.")
print(f"Records: {summary['total_records']:,}")
print(f"Revenue: ${summary['total_revenue']:,}")
