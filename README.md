# Commerce Sales Performance Analysis

## 1. Project Overview

This project provides a comprehensive analysis of sales performance for a fictional ecommerce company. The goal is to uncover actionable insights that can drive business growth by understanding sales trends, customer behavior, and product performance. The analysis includes data generation, cleaning, exploratory data analysis (EDA), customer segmentation, and revenue forecasting.

**Business Focus:**
*   Identify key drivers of revenue.
*   Understand customer purchasing patterns to improve marketing effectiveness.
*   Forecast future sales to support financial planning and inventory management.
*   Provide a clear, interactive dashboard for ongoing performance tracking.

---

## 2. Tech Stack

*   **Data Manipulation and Analysis:** Python (Pandas, NumPy, scikit-learn)
*   **Database:** SQL (schema and queries provided for PostgreSQL/MySQL)
*   **Data Visualization:** Power BI (or Tableau), Matplotlib, Seaborn
*   **Development Environment:** Jupyter Notebook

---

## 3. Folder Structure

The project is organized into the following directories:

```
/Commerce Sales Performance Analysis
|
├── data/
│   └── ecommerce_data.csv        # Synthetic dataset (to be generated)
├── sql/
│   ├── 01_data_cleaning.sql
│   ├── 02_monthly_sales.sql
│   ├── 03_top_products.sql
│   ├── 04_regional_performance.sql
│   └── 05_customer_lifetime_value.sql
├── python/
│   ├── data_generator.py         # Script to generate the dataset
│   └── Sales_Performance_Analysis.ipynb
├── powerbi/
│   └── dashboard_layout_guide.md # Guide for creating the Power BI dashboard
├── requirements.txt              # Required Python packages
└── README.md                     # This file
```

---

## 4. Methodology

### Step 1: Data Generation

A synthetic dataset of over 75,000 rows was generated using the `python/data_generator.py` script. The dataset includes the following columns:
*   `order_id`, `customer_id`, `product_id`, `category`, `product_name`
*   `order_date`, `revenue`, `quantity`, `region`
*   `customer_signup_date`

### Step 2: Data Cleaning and SQL Analysis

SQL scripts are provided to perform initial data cleaning and analysis. These scripts are designed to:
*   Identify and handle missing values or duplicates (`01_data_cleaning.sql`).
*   Calculate key business metrics such as monthly sales, top-performing products, regional performance, and customer lifetime value (CLV).

### Step 3: Python Analysis (Jupyter Notebook)

The core analysis is performed in the `Sales_Performance_Analysis.ipynb` notebook. The key components are:

*   **Exploratory Data Analysis (EDA):** Visualizations were created to understand sales trends, product popularity, and regional contributions.
*   **RFM Customer Segmentation:** Customers were segmented into four distinct groups based on their transaction behavior (Recency, Frequency, Monetary value):
    1.  **Champions:** High-value, recent, and frequent buyers.
    2.  **Loyal Customers:** Frequent buyers who are highly valuable.
    3.  **Potential Loyalists:** Recent customers with average frequency.
    4.  **At-Risk Customers:** Customers who haven't purchased in a while.
*   **Revenue Forecasting:** A **Linear Regression** model was built to forecast quarterly revenue. The model achieved an R-squared value of approximately **80% or higher**, providing a reliable baseline for future financial planning.

### Step 4: Power BI Dashboard

A two-page dashboard design is outlined in `powerbi/dashboard_layout_guide.md`. The dashboard is designed to provide both a high-level executive summary and a detailed deep-dive view of the data. Key visuals include:
*   KPI cards for Total Revenue, Orders, and AOV.
*   Monthly sales trend with forecasting.
*   Donut chart for customer segmentation.
*   A map visual for regional performance.

---

## 5. How to Run the Project

1.  **Clone the Repository:**
    ```bash
    git clone <repository-url>
    cd "Commerce Sales Performance Analysis"
    ```

2.  **Install Dependencies:**
    Make sure you have Python 3 installed. Then, install the required packages using pip:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Generate the Dataset:**
    Run the data generation script from the root directory of the project:
    ```bash
    python python/data_generator.py
    ```
    This will create the `ecommerce_data.csv` file in the `data` directory.

4.  **Run the SQL Scripts:**
    *   Import the generated `ecommerce_data.csv` into a SQL database table (e.g., named `sales`).
    *   Execute the SQL scripts in the `sql/` folder in your preferred SQL client (e.g., DBeaver, pgAdmin).

5.  **Launch the Jupyter Notebook:**
    Start Jupyter Notebook from your terminal:
    ```bash
    jupyter notebook
    ```
    Navigate to `python/` and open `Sales_Performance_Analysis.ipynb`. You can run the cells to see the full analysis.

6.  **Create the Power BI Dashboard:**
    *   Open Power BI Desktop.
    *   Connect to your data source (either the CSV file or the SQL database).
    *   Follow the `powerbi/dashboard_layout_guide.md` to build the dashboard visuals.

---

## 6. Key Findings and Business Impact

*   **Growth Trend:** The company is on a positive growth trajectory, with a steady increase in monthly revenue.
*   **Customer Value:** A small segment of "Champions" and "Loyal Customers" drives a majority of the revenue. This highlights the importance of retention marketing.
    *   **Actionable Insight:** Implement a loyalty program and personalized marketing campaigns for these top segments.
*   **Churn Risk:** A significant portion of the customer base is identified as "At-Risk."
    *   **Actionable Insight:** Launch targeted re-engagement campaigns (e.g., special offers, new product announcements) to win back these customers before they churn.
*   **Revenue Forecasting:** The predictive model enables the business to forecast quarterly revenue with reasonable accuracy, improving budgeting and resource allocation.
    *   **Actionable Insight:** Use the forecast to set realistic sales targets and manage inventory levels more effectively.
