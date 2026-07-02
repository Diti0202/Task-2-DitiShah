import pandas as pd
import numpy as np

# 1. Load the Data
df = pd.read_excel("Dataset for Data Analytics.xlsx")

# ==========================================
# 2. BASIC STATISTICS (Mean, Median, Count)
# ==========================================
print("--- BASIC STATISTICS ---")
total_transactions = df['OrderID'].count()
total_revenue = df['TotalPrice'].sum()
mean_order_value = df['TotalPrice'].mean()
median_order_value = df['TotalPrice'].median()

print(f"Total Transactions: {total_transactions:,}")
print(f"Total Revenue: ${total_revenue:,.2f}")
print(f"Mean Order Value: ${mean_order_value:,.2f}")
print(f"Median Order Value: ${median_order_value:,.2f}\n")

# Get a quick summary of all numerical columns (Count, Mean, Std, Min, Max, Quartiles)
print("Numerical Summary:")
print(df[['Quantity', 'UnitPrice', 'ItemsInCart', 'TotalPrice']].describe().round(2))
print("\n")


# ==========================================
# 3. IDENTIFY TRENDS
# ==========================================
print("--- TRENDS & PATTERNS ---")

# Trend A: Product Performance
product_trend = df.groupby('Product').agg(
    Units_Sold=('Quantity', 'sum'),
    Gross_Revenue=('TotalPrice', 'sum'),
    Avg_Unit_Price=('UnitPrice', 'mean')
).sort_values(by='Gross_Revenue', ascending=False)

print("Product Performance Ranking:")
print(product_trend.round(2))
print("\n")

# Trend B: Order Status Distribution (Percentage)
status_distribution = df['OrderStatus'].value_counts(normalize=True) * 100
print("Order Status Breakdown (%):")
print(status_distribution.round(2))
print("\n")

# Trend C: Revenue by Referral Source
referral_trend = df.groupby('ReferralSource')['TotalPrice'].sum().sort_values(ascending=False)
print("Revenue by Referral Source:")
print(referral_trend.round(2))
print("\n")


# ==========================================
# 4. IDENTIFY OUTLIERS (IQR Method)
# ==========================================
print("--- OUTLIER DETECTION ---")

# Calculate Q1, Q3, and the Interquartile Range (IQR) for TotalPrice
q1 = df['TotalPrice'].quantile(0.25)
q3 = df['TotalPrice'].quantile(0.75)
iqr = q3 - q1

# Define upper and lower bounds for statistically "normal" data
lower_bound = q1 - (1.5 * iqr)
upper_bound = q3 + (1.5 * iqr)

# Isolate the outliers
outliers = df[(df['TotalPrice'] < lower_bound) | (df['TotalPrice'] > upper_bound)]

print(f"Statistical Lower Bound: ${lower_bound:,.2f}")
print(f"Statistical Upper Bound: ${upper_bound:,.2f}")
print(f"Total Outliers Found: {len(outliers)}")

# Display the top 5 largest outliers
if len(outliers) > 0:
    print("\nTop Outlier Transactions:")
    print(outliers[['OrderID', 'Product', 'Quantity', 'UnitPrice', 'TotalPrice']].sort_values(by='TotalPrice', ascending=False).head())