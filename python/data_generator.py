
import pandas as pd
import numpy as np
import random
from faker import Faker
from datetime import datetime, timedelta

# Initialize Faker
fake = Faker()

# --- Configuration ---
NUM_ROWS = 75000
OUTPUT_PATH = 'data/ecommerce_data.csv'

# --- Master Data ---
CATEGORIES = {
    'Electronics': ['Laptop', 'Smartphone', 'Headphones', 'Camera', 'Smartwatch'],
    'Clothing': ['T-Shirt', 'Jeans', 'Jacket', 'Dress', 'Socks'],
    'Home Goods': ['Coffee Maker', 'Blender', 'Toaster', 'Vaccum Cleaner', 'Lamp'],
    'Books': ['Fiction', 'Non-Fiction', 'Sci-Fi', 'Mystery', 'Biography'],
    'Sports': ['Basketball', 'Yoga Mat', 'Dumbbells', 'Running Shoes', 'Tent']
}
REGIONS = ['North', 'South', 'East', 'West']

# --- Helper Functions ---
def generate_product_and_category():
    """Selects a random category and a product from that category."""
    category = random.choice(list(CATEGORIES.keys()))
    product = random.choice(CATEGORIES[category])
    return product, category

def generate_dates(base_date):
    """Generates a signup date before the order date."""
    signup_delta = timedelta(days=random.randint(10, 730))
    signup_date = base_date - signup_delta
    return signup_date

# --- Data Generation ---
def generate_data(num_rows):
    """Generates the full dataset."""
    data = []
    customer_ids = [fake.uuid4() for _ in range(num_rows // 5)] # Re-using customer IDs

    for i in range(num_rows):
        # Basic Order Info
        order_id = fake.uuid4()
        customer_id = random.choice(customer_ids)
        product_id = fake.uuid4()

        # Product and Category
        product, category = generate_product_and_category()

        # Order Date and Customer Signup Date
        order_date = fake.date_time_between(start_date='-3y', end_date='now').date()
        signup_date = generate_dates(order_date)

        # Financials and Quantity
        quantity = random.randint(1, 5)
        revenue = round(random.uniform(20.50, 750.80) * quantity, 2)

        # Region
        region = random.choice(REGIONS)

        data.append([
            order_id,
            customer_id,
            product_id,
            category,
            product, # Adding product name for easier analysis
            order_date,
            revenue,
            quantity,
            region,
            signup_date
        ])
    return data

# --- Main Execution ---
if __name__ == "__main__":
    print(f"Generating {NUM_ROWS} rows of synthetic ecommerce data...")

    # Define columns
    columns = [
        'order_id',
        'customer_id',
        'product_id',
        'category',
        'product_name',
        'order_date',
        'revenue',
        'quantity',
        'region',
        'customer_signup_date'
    ]

    # Generate and save data
    ecommerce_data = generate_data(NUM_ROWS)
    df = pd.DataFrame(ecommerce_data, columns=columns)

    # Ensure correct data types
    df['order_date'] = pd.to_datetime(df['order_date'])
    df['customer_signup_date'] = pd.to_datetime(df['customer_signup_date'])
    df['revenue'] = df['revenue'].astype(float)
    df['quantity'] = df['quantity'].astype(int)

    # Save to CSV
    df.to_csv(OUTPUT_PATH, index=False)

    print(f"Successfully generated and saved data to {OUTPUT_PATH}")
    print("\nFirst 5 rows of the dataset:")
    print(df.head())
    print(f"\nDataset shape: {df.shape}")
