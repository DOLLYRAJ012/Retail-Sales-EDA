# 📊 Retail Sales Data Analysis (EDA)

An Exploratory Data Analysis (EDA) project on B2B retail sales data using Python, Pandas, NumPy, Matplotlib, and Seaborn.

The project focuses on analyzing sales transactions, identifying sales trends, understanding customer purchasing behaviour, and generating meaningful business insights through data analysis and visualization.

## 🚀 Live Dashboard

Explore the live Retail Sales Analytics Dashboard here:

👉 **[Click Here to View Live Dashboard](https://retail-sales-eda.streamlit.app/)**

---

## 📌 Project Overview

The objective of this project is to explore and analyze a B2B retail sales dataset to understand business performance and customer purchasing patterns.

Using Python-based data analysis techniques, the project examines sales transactions, product performance, customer contributions, geographical sales distribution, and relationships between numerical variables.

The analysis helps identify important business patterns and provides actionable recommendations to support data-driven decision-making.

---

## 🎯 Project Objectives

- Understand the structure and quality of the sales dataset.
- Identify missing values and duplicate records.
- Perform data cleaning and preprocessing.
- Calculate descriptive statistical measures.
- Analyze monthly sales trends.
- Explore customer purchasing behaviour.
- Identify the top 10 customers by revenue.
- Analyze geographical sales performance.
- Identify the top 10 best-selling products.
- Analyze product-wise and category-wise revenue.
- Perform correlation analysis using a heatmap.
- Generate meaningful business insights and recommendations.

---

## 🛠️ Technologies & Tools Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical calculations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Jupyter Notebook | Interactive data analysis |
| Git | Version control |
| GitHub | Project hosting and portfolio |

---

## 📂 Project Structure

```text
Retail-Sales-EDA/
│
├── Retail_Sales_EDA.ipynb
│
├── b2b_invoices.csv
│
├── README.md
│
├── requirements.txt
│
└── .gitignore
```

---

## 📊 Dataset Description

**Dataset Name:** B2B Invoices Dataset

**File Name:** `b2b_invoices.csv`

**Dataset Size:**
- Total Records: 5,000
- Total Columns: 16
- Missing Values: 0
- Duplicate Records Removed: 0

The dataset contains B2B retail sales transaction information, including customer details, product information, invoice details, transaction dates, quantities, prices, revenue, costs, and profit margins.

### Dataset Columns

| Column Name | Description |
|---|---|
| order_date | Date of the order |
| invoice_no | Invoice identification number |
| customer_id | Unique customer identification |
| countery | Country information (as named in the dataset) |
| customer | Customer name |
| product_id | Product identification number |
| product | Product name |
| category | Product category |
| segment | Customer or business segment |
| quantity | Number of products sold |
| unit_cost | Cost per product unit |
| unit_price | Selling price per unit |
| revenue | Total sales revenue |
| cost | Total product cost |
| margin | Sales margin |
| ship_date | Shipping date |

---

## 🔍 Project Workflow

### 1. Data Loading and Initial Inspection

- Imported the required Python libraries.
- Loaded the CSV dataset using Pandas.
- Checked dataset shape and dimensions.
- Inspected column names and data types.
- Used `head()` to preview records.
- Examined dataset information using `info()`.

**Result:**
- 5,000 records.
- 16 columns.
- 3 float columns.
- 6 integer columns.
- 7 object columns.

### 2. Data Cleaning and Preprocessing

Performed the following operations:

- Checked missing values using `isnull().sum()`.
- Identified duplicate records.
- Removed duplicate records using `drop_duplicates()`.
- Converted `order_date` into datetime format.
- Converted `ship_date` into datetime format.
- Prepared the dataset for further analysis.

**Data Cleaning Results:**

| Data Quality Check | Result |
|---|---|
| Original Dataset Shape | (5000, 16) |
| Dataset Shape After Removing Duplicates | (5000, 16) |
| Missing Values | 0 |
| Duplicate Records Removed | 0 |

### 3. Descriptive Statistical Analysis

Performed statistical analysis to understand the distribution of numerical variables.

Calculated:

- Mean
- Median
- Mode
- Standard Deviation
- Minimum and Maximum values
- Quartiles

These measures help understand sales distribution, product quantities, pricing, revenue, cost, and margins.

### 4. Time Series Analysis

Analyzed sales performance over time using transaction dates.

Performed:

- Monthly sales analysis.
- Date-based sales grouping.
- Monthly sales trend visualization.
- Year, month, and quarter feature extraction.

**Visualization:** Monthly Sales Trend Line Chart.

### 5. Customer Analysis

Analyzed customer purchasing behaviour using customer-related information.

Performed:

- Customer-wise revenue analysis.
- Top 10 customers by revenue.
- Customer contribution to overall sales.

**Visualization:** Top 10 Customers by Revenue.

### 6. Geographical Sales Analysis

Explored sales performance across geographical locations.

Performed:

- Country-wise revenue analysis.
- Identified countries contributing to sales.
- Compared revenue across geographical locations.

**Visualization:** Top 10 Countries by Revenue.

### 7. Product Analysis

Analyzed product performance to identify important products contributing to sales.

Performed:

- Top 10 best-selling products based on quantity sold.
- Product-wise revenue analysis.
- Revenue comparison across products.

**Visualizations:**
- Top 10 Best-Selling Products.
- Top 10 Products by Revenue.

### 8. Category-wise Revenue Analysis

Analyzed revenue generated by different product categories.

Used Pandas `groupby()` to calculate total revenue for each category.

**Visualization:** Category-wise Revenue Analysis.

### 9. Correlation Analysis

Performed correlation analysis using numerical columns.

Used:

- Pandas correlation matrix.
- Seaborn heatmap.
- Numerical variable comparison.

The correlation heatmap helps understand relationships between variables such as quantity, unit price, revenue, cost, and margin.

**Visualization:** Correlation Heatmap.

---

## 📈 Key Business Insights

The analysis explores the following business areas:

1. **Product Performance:** Identifies products with high sales quantities and revenue contributions.

2. **Customer Contribution:** Helps identify high-value customers based on their revenue contribution.

3. **Geographical Performance:** Examines how revenue is distributed across different countries.

4. **Sales Trends:** Helps understand changes in sales performance over time.

5. **Category Performance:** Compares revenue generated by different product categories.

6. **Variable Relationships:** Uses correlation analysis to understand relationships between numerical sales variables.

7. **Business Performance:** Examines revenue, cost, and margin to understand sales and profitability patterns.

---

## 💡 Business Recommendations

Based on the analysis, businesses can consider the following strategies:

### 1. Inventory Optimization
Maintain sufficient inventory for products with high sales quantities and avoid unnecessary stock of slow-moving products.

### 2. Customer Retention
Identify high-revenue customers and develop loyalty programs, personalized offers, and long-term customer relationships.

### 3. Sales Strategy
Focus marketing campaigns on products and categories that contribute significantly to total revenue.

### 4. Market Expansion
Analyze geographical sales performance to identify potential markets and opportunities for business expansion.

### 5. Seasonal Planning
Use monthly sales trends to plan inventory, promotions, and marketing campaigns.

### 6. Profitability Improvement
Monitor product costs, selling prices, and margins to identify opportunities to improve profitability.

---

## 📊 Project Visualizations

The Jupyter Notebook includes the following visualizations:

| Visualization | Purpose |
|---|---|
| Monthly Sales Trend | Analyze sales performance over time |
| Top 10 Customers by Revenue | Identify valuable customers |
| Top 10 Countries by Revenue | Compare geographical sales |
| Top 10 Best-Selling Products | Identify products with high quantities sold |
| Top 10 Products by Revenue | Identify high-revenue products |
| Category-wise Revenue | Compare product category performance |
| Correlation Heatmap | Understand relationships between numerical variables |

All charts and analysis outputs are available in the Jupyter Notebook.

---

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/DOLLYRAJ012/Retail-Sales-EDA.git
```

### Step 2: Navigate to Project Directory

```bash
cd Retail-Sales-EDA
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Open Jupyter Notebook

```bash
jupyter notebook
```

### Step 5: Run the Project

Open:

`Retail_Sales_EDA.ipynb`

Run the notebook cells from top to bottom to reproduce the analysis.

**Note:** Keep `b2b_invoices.csv` in the project root directory, as required by the current project structure.

---

## 📦 Requirements

The project uses the following Python libraries:

```text
pandas
numpy
matplotlib
seaborn
jupyter
notebook
```

---

## 🚀 Future Improvements

The project can be extended with the following improvements:

- Perform advanced customer segmentation using RFM analysis and K-Means clustering.
- Build sales forecasting models.
- Develop an interactive sales dashboard using Power BI.
- Apply machine learning techniques to predict customer purchasing behaviour.
- Create automated sales reports.
- Perform advanced profitability and customer lifetime value analysis.

---

## 👩‍💻 Author

**Dolly Raj**

GitHub: [DOLLYRAJ012](https://github.com/DOLLYRAJ012)

**Project Repository:**  
[Retail Sales Data Analysis (EDA)](https://github.com/DOLLYRAJ012/Retail-Sales-EDA)

**Jupyter Notebook:**  
[View Complete EDA Notebook](https://github.com/DOLLYRAJ012/Retail-Sales-EDA/blob/main/Retail_Sales_EDA.ipynb)

---

## ⭐ Acknowledgement

This project was developed as part of a practical Data Analytics project to strengthen skills in Python programming, data cleaning, exploratory data analysis, statistical analysis, and data visualization.

If you find this project useful, consider giving it a ⭐ on GitHub!
