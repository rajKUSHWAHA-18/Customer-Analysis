import csv
from datetime import datetime
from collections import defaultdict
import math

file_path = r'c:\Users\rajjj\Desktop\Internship\customer\ecommerce_customer_data_custom_ratios.csv'

categories_count = defaultdict(int)
monthly_sales = defaultdict(float)
monthly_counts = defaultdict(int)

quantities = []
amounts = []

age_groups = {
    '<25': {'count': 0, 'total_amount': 0, 'categories': defaultdict(int)},
    '25-34': {'count': 0, 'total_amount': 0, 'categories': defaultdict(int)},
    '35-44': {'count': 0, 'total_amount': 0, 'categories': defaultdict(int)},
    '45-54': {'count': 0, 'total_amount': 0, 'categories': defaultdict(int)},
    '55-64': {'count': 0, 'total_amount': 0, 'categories': defaultdict(int)},
    '65+': {'count': 0, 'total_amount': 0, 'categories': defaultdict(int)},
}

def get_age_group(age):
    if age < 25: return '<25'
    elif age < 35: return '25-34'
    elif age < 45: return '35-44'
    elif age < 55: return '45-54'
    elif age < 65: return '55-64'
    else: return '65+'

total_records = 0
returns_count = 0
customer_churn = {}

with open(file_path, 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        total_records += 1
        
        cat = row['Product Category']
        categories_count[cat] += 1
        
        try:
            dt = datetime.strptime(row['Purchase Date'], '%Y-%m-%d %H:%M:%S')
            month = dt.month
            amount = float(row['Total Purchase Amount'])
            monthly_sales[month] += amount
            monthly_counts[month] += 1
        except ValueError:
            pass
            
        try:
            qty = float(row['Quantity'])
            amt = float(row['Total Purchase Amount'])
            quantities.append(qty)
            amounts.append(amt)
        except ValueError:
            pass
            
        try:
            if row['Customer Age']:
                age = float(row['Customer Age'])
                group = get_age_group(age)
                amt = float(row['Total Purchase Amount'])
                age_groups[group]['count'] += 1
                age_groups[group]['total_amount'] += amt
                age_groups[group]['categories'][cat] += 1
        except ValueError:
            pass
            
        try:
            if row['Returns'] == '1.0':
                returns_count += 1
        except ValueError:
            pass
            
        cust_id = row['Customer ID']
        try:
            if row['Churn']:
                churn = int(row['Churn'])
                if cust_id not in customer_churn:
                    customer_churn[cust_id] = churn
        except ValueError:
            pass

print("--- Top Categories ---")
sorted_cats = sorted(categories_count.items(), key=lambda x: x[1], reverse=True)
for cat, count in sorted_cats:
    print(f"{cat}: {count}")

print("\n--- Monthly Purchase Trends ---")
print("Month | Purchases | Total Sales")
for month in range(1, 13):
    print(f"{month:02d} | {monthly_counts[month]:9d} | ${monthly_sales[month]:.2f}")

print("\n--- Correlation Quantity vs Total Amount ---")
if len(quantities) > 1:
    mean_q = sum(quantities) / len(quantities)
    mean_a = sum(amounts) / len(amounts)
    numerator = sum((q - mean_q) * (a - mean_a) for q, a in zip(quantities, amounts))
    sum_sq_q = sum((q - mean_q) ** 2 for q in quantities)
    sum_sq_a = sum((a - mean_a) ** 2 for a in amounts)
    if sum_sq_q > 0 and sum_sq_a > 0:
        corr = numerator / math.sqrt(sum_sq_q * sum_sq_a)
        print(f"Correlation: {corr:.4f}")

print("\n--- Age Impact ---")
for group, data in age_groups.items():
    if data['count'] > 0:
        avg_amt = data['total_amount'] / data['count']
        top_cat = max(data['categories'].items(), key=lambda x: x[1])[0] if data['categories'] else "N/A"
        print(f"Age {group}: Avg Amount = ${avg_amt:.2f}, Top Category = {top_cat}")

print("\n--- Returns and Churn ---")
if total_records > 0:
    return_rate = (returns_count / total_records) * 100
    print(f"Overall Return Rate: {return_rate:.2f}%")

if len(customer_churn) > 0:
    churn_rate = (sum(customer_churn.values()) / len(customer_churn)) * 100
    print(f"Overall Churn Rate (per customer): {churn_rate:.2f}%")
