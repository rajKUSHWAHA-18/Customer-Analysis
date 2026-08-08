import pandas as pd
import warnings
warnings.filterwarnings('ignore')

file_path = r'c:\Users\rajjj\Desktop\Internship\customer\ecommerce_customer_data_custom_ratios.csv'
df = pd.read_csv(file_path)

print("--- Top Categories ---")
print(df['Product Category'].value_counts().head(10))

print("\n--- Monthly Purchase Trends ---")
df['Purchase Date'] = pd.to_datetime(df['Purchase Date'])
df['Month'] = df['Purchase Date'].dt.month
monthly_sales = df.groupby('Month')['Total Purchase Amount'].sum()
monthly_counts = df['Month'].value_counts().sort_index()
print("Sales by Month:")
print(monthly_sales)
print("\nNumber of Purchases by Month:")
print(monthly_counts)

print("\n--- Correlation Quantity vs Total Amount ---")
corr = df['Quantity'].corr(df['Total Purchase Amount'])
print(f"Correlation: {corr:.4f}")

print("\n--- Age Impact ---")
bins = [0, 25, 35, 45, 55, 65, 100]
labels = ['<25', '25-34', '35-44', '45-54', '55-64', '65+']
df['Age Group'] = pd.cut(df['Customer Age'], bins=bins, labels=labels)
print("Average Purchase Amount by Age Group:")
print(df.groupby('Age Group', observed=True)['Total Purchase Amount'].mean())

print("\n--- Returns and Churn ---")
return_rate = df['Returns'].mean() * 100
print(f"Overall Return Rate: {return_rate:.2f}%")

customer_df = df.groupby('Customer ID').first()
churn_rate = customer_df['Churn'].mean() * 100
print(f"Overall Churn Rate: {churn_rate:.2f}%")
