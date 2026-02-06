import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import datetime as dt

# Set plot style
sns.set(style='whitegrid')
plt.rcParams['figure.figsize'] = (12, 6)

# Load the dataset
df = pd.read_csv('data/ecommerce_data.csv', parse_dates=['order_date', 'customer_signup_date'])

# Display basic information
print("Dataset Shape:", df.shape)
print("First 5 Rows:")
# display(df.head())
print("Data Info:")
df.info()
print("Missing Values:")
print(df.isnull().sum())


# Monthly Sales Trend
df['order_month'] = df['order_date'].dt.to_period('M')
monthly_sales = df.groupby('order_month')['revenue'].sum().reset_index()
monthly_sales['order_month'] = monthly_sales['order_month'].dt.to_timestamp()

plt.figure(figsize=(14, 7))
sns.lineplot(data=monthly_sales, x='order_month', y='revenue')
plt.title('Monthly Sales Revenue Trend')
plt.xlabel('Month')
plt.ylabel('Total Revenue')
plt.show()

# Top 10 Products by Revenue
top_products = df.groupby('product_name')['revenue'].sum().nlargest(10).reset_index()

plt.figure(figsize=(12, 8))
sns.barplot(data=top_products, x='revenue', y='product_name', palette='viridis')
plt.title('Top 10 Products by Revenue')
plt.xlabel('Total Revenue')
plt.ylabel('Product Name')
plt.show()


# --- RFM Calculation ---
snapshot_date = df['order_date'].max() + dt.timedelta(days=1)

# Calculate Recency, Frequency, Monetary
rfm_df = df.groupby('customer_id').agg({
    'order_date': lambda date: (snapshot_date - date.max()).days,
    'order_id': 'count',
    'revenue': 'sum'
}).rename(columns={'order_date': 'Recency', 'order_id': 'Frequency', 'revenue': 'MonetaryValue'})

# --- RFM Scoring ---
# Create labels and assign scores
r_labels = range(4, 0, -1)
f_labels = range(1, 5)
m_labels = range(1, 5)

rfm_df['R_Score'] = pd.qcut(rfm_df['Recency'], q=4, labels=r_labels)
rfm_df['F_Score'] = pd.qcut(rfm_df['Frequency'].rank(method='first'), q=4, labels=f_labels)
rfm_df['M_Score'] = pd.qcut(rfm_df['MonetaryValue'], q=4, labels=m_labels)

# Combine scores
rfm_df['RFM_Score'] = rfm_df.R_Score.astype(str) + rfm_df.F_Score.astype(str) + rfm_df.M_Score.astype(str)

# --- Customer Segmentation ---
def segment_customer(df):
    if df['R_Score'] >= 3 and df['F_Score'] >= 3 and df['M_Score'] >= 3:
        return 'Champions'
    elif df['R_Score'] >= 3 and df['F_Score'] >= 1 and df['M_Score'] >= 2:
        return 'Loyal Customers'
    elif df['R_Score'] >= 2 and df['F_Score'] >= 2 and df['M_Score'] >= 2:
        return 'Potential Loyalists'
    else:
        return 'At-Risk Customers'

rfm_df['Segment'] = rfm_df.apply(segment_customer, axis=1)

# Visualize Segments
segment_counts = rfm_df['Segment'].value_counts().reset_index()
segment_counts.columns = ['Segment', 'Count']

plt.figure(figsize=(10, 6))
sns.barplot(data=segment_counts, x='Segment', y='Count', palette='rocket')
plt.title('Customer Segments Distribution')
plt.xlabel('Segment')
plt.ylabel('Number of Customers')
plt.xticks(rotation=45)
plt.show()


# Prepare data for forecasting
df['order_quarter'] = df['order_date'].dt.to_period('Q')
quarterly_revenue = df.groupby('order_quarter')['revenue'].sum().reset_index()
quarterly_revenue['order_quarter'] = quarterly_revenue['order_quarter'].dt.to_timestamp()
quarterly_revenue['time_index'] = np.arange(len(quarterly_revenue))

# Split data into training and testing sets
X = quarterly_revenue[['time_index']]
y = quarterly_revenue['revenue']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=False)

# Train the model
model = LinearRegression()
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Plot the results
plt.figure(figsize=(12, 7))
plt.plot(quarterly_revenue['order_quarter'], quarterly_revenue['revenue'], label='Actual Revenue')
plt.plot(quarterly_revenue.loc[X_test.index, 'order_quarter'], y_pred, label='Forecasted Revenue', linestyle='--')
plt.title('Quarterly Revenue Forecast')
plt.xlabel('Quarter')
plt.ylabel('Revenue')
plt.legend()
plt.show()


r2 = r2_score(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))

print(f"Model R-squared: {r2:.4f}")
print(f"Root Mean Squared Error: {rmse:.2f}")

# Check if R-squared meets the target
if r2 >= 0.80:
    print("Model accuracy meets the target of ~80%+")
else:
    print("Model accuracy does not meet the target. Further feature engineering or a different model might be needed.")
