# Power BI Dashboard Layout Guide

This document outlines the design and layout for the **Commerce Sales Performance Analysis** dashboard.

---

## **Dashboard Title:** Commerce Sales Performance Overview

---

### **Page 1: Executive Summary**

This page provides a high-level overview of the key performance indicators (KPIs) and major insights.

#### **Layout (2x2 Grid + KPI Bar):**

**Top KPI Bar:** A series of cards running across the top of the dashboard.

1.  **Total Revenue:**
    *   **Visual:** KPI Card
    *   **Value:** SUM(sales[revenue])
    *   **Formatting:** Displayed in millions or thousands (e.g., "$1.2M"). Include a subtle trend indicator (e.g., small line chart showing revenue over the last 12 months).

2.  **Total Orders:**
    *   **Visual:** KPI Card
    *   **Value:** COUNT(sales[order_id])
    *   **Formatting:** Displayed as a whole number.

3.  **Average Order Value (AOV):**
    *   **Visual:** KPI Card
    *   **Value:** AVERAGE(sales[revenue])
    *   **Formatting:** Displayed as currency.

4.  **Total Customers:**
    *   **Visual:** KPI Card
    *   **Value:** DISTINCTCOUNT(sales[customer_id])
    *   **Formatting:** Displayed as a whole number.

---

**Main Grid:**

**1. Monthly Sales Trend (Top-Left):**
*   **Visual:** Area Chart or Line Chart
*   **X-Axis:** `order_date` (Month and Year)
*   **Y-Axis:** `Total Revenue` (SUM of revenue)
*   **Features:**
    *   Enable drill-down from Year to Quarter to Month.
    *   Add a forecast line (using Power BI's built-in analytics).
*   **Title:** Monthly Sales Revenue

**2. Top 5 Products by Revenue (Top-Right):**
*   **Visual:** Horizontal Bar Chart
*   **Y-Axis:** `product_name`
*   **X-Axis:** `Total Revenue`
*   **Features:**
    *   Data labels showing the exact revenue for each product.
    *   Filter to show only the Top 5 products.
*   **Title:** Top 5 Products

**3. Customer Segments (Bottom-Left):**
*   **Visual:** Donut Chart or Treemap
*   **Legend/Group:** `Segment` (from the RFM analysis in the Python notebook)
*   **Values:** `Count of Customers`
*   **Features:**
    *   Data labels showing the percentage of customers in each segment.
    *   Colors assigned to each segment for easy identification (e.g., Champions in green, At-Risk in red).
*   **Title:** Customer Segmentation

**4. Regional Performance (Bottom-Right):**
*   **Visual:** Map
*   **Location:** `region`
*   **Bubble Size:** `Total Revenue`
*   **Features:**
    *   Tooltips on the map to show detailed stats for each region (Total Revenue, Total Orders, AOV).
*   **Title:** Revenue by Region

---

### **Page 2: Deep Dive Analysis**

This page allows for more detailed exploration of products, customers, and trends.

#### **Layout:**

**1. Customer Lifetime Value (CLV) Distribution (Left):**
*   **Visual:** Histogram or a Scatter Plot
*   **Histogram:**
    *   **X-Axis:** `Historical CLV` (binned)
    *   **Y-Axis:** `Count of Customers`
*   **Scatter Plot:**
    *   **X-Axis:** `Purchase Frequency`
    *   **Y-Axis:** `Average Order Value`
    *   **Bubble Size:** `Total Revenue (CLV)`
*   **Title:** Customer Value Distribution

**2. Product Performance Table (Right):**
*   **Visual:** Matrix
*   **Rows:** `category`, `product_name`
*   **Values:**
    *   `Total Revenue`
    *   `Total Quantity Sold`
    *   `Average Price` (Revenue / Quantity)
*   **Features:**
    *   Conditional formatting (data bars or color scales) on the revenue and quantity columns to easily spot top performers.
    *   Enable users to sort by any column.
*   **Title:** Detailed Product Performance

---

### **Interactivity and Filters:**

*   **Global Filters:**
    *   **Date Slicer:** A slicer for `order_date` at the top of both pages to allow users to select a specific time frame (e.g., Last Year, This Quarter).
    *   **Region Filter:** A slicer to filter the entire dashboard by one or more regions.
*   **Cross-filtering:** All visuals on a page should be interactive. For example, clicking on the "Champions" segment in the donut chart should filter all other visuals on the page to show data only for those customers.
*   **Drill-through:** Create a drill-through page from the "Customer Segments" chart to a new page showing the list of customers within the selected segment.
