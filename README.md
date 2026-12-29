# 📊 Retail Sales Data Analysis (EDA)

## 📌 Project Overview

This project focuses on performing Exploratory Data Analysis (EDA) on a B2B retail sales dataset using Python.

The main objective is to analyze sales transactions, identify business trends, understand customer purchasing behaviour, and discover useful insights that can help businesses make data-driven decisions.

The project uses Python libraries such as Pandas, NumPy, Matplotlib, and Seaborn for data cleaning, statistical analysis, and data visualization.

---

## 🎯 Project Objectives

- Understand the structure and quality of the sales dataset.
- Identify and handle missing values and duplicate records.
- Perform descriptive statistical analysis.
- Analyze monthly and quarterly sales trends.
- Understand customer purchasing patterns.
- Identify the top 10 best-selling products.
- Analyze revenue by product category.
- Study relationships between numerical variables using correlation analysis.
- Generate actionable business recommendations.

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
| Git & GitHub | Version control and project hosting |

---

## 📂 Project Structure

```text
Retail_Sales_EDA/
│
├── data/
│   └── b2b_invoices.csv
│
├── notebooks/
│   └── Retail_Sales_EDA.ipynb
│
├── images/
│   └── visualization_images/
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

The dataset contains B2B sales transaction information.

The analysis will explore available information related to:

- Invoice details
- Product information
- Customer information
- Transaction dates
- Product quantities
- Product prices
- Sales revenue
- Geographical sales information

*Note: Actual dataset columns and record counts will be documented after dataset inspection.*

---

## 🔍 Project Workflow

### 1. Data Loading and Initial Inspection

- Load the CSV dataset using Pandas.
- Check dataset shape and dimensions.
- Inspect column names and data types.
- Identify missing values.
- Check duplicate records.

### 2. Data Cleaning

- Handle missing values.
- Remove duplicate records where appropriate.
- Convert date columns into datetime format.
- Check and correct inconsistent data.
- Prepare data for analysis.

### 3. Descriptive Statistical Analysis

Calculate:

- Mean
- Median
- Mode
- Standard Deviation

These statistics help understand the distribution and variation of numerical variables.

### 4. Time Series Analysis

Analyze sales performance over time using:

- Monthly sales trends.
- Quarterly sales trends.

Line charts will be used to identify sales growth, decline, and seasonal patterns.

### 5. Customer Analysis

Explore customer purchasing behaviour using available customer information.

Analysis may include:

- Customer distribution.
- Top customers by revenue.
- Geographical customer analysis.

### 6. Product Analysis

- Identify the top 10 best-selling products.
- Analyze product-wise revenue.
- Compare revenue across product categories, where category information is available.

### 7. Correlation Analysis

Create a correlation matrix using numerical variables.

A Seaborn heatmap will help identify positive and negative relationships between variables.

### 8. Additional Visualization

Create additional visualizations to discover non-obvious patterns in sales data, such as revenue distribution and geographical sales performance.

---

## 📈 Key Business Insights

The analysis aims to identify:

1. Products contributing the highest sales.
2. Months and quarters with the strongest sales performance.
3. Customers contributing significantly to total revenue.
4. Countries generating the highest revenue.
5. Relationships between product quantity, price, and revenue.
6. Sales distribution and unusual transaction patterns.

*Actual findings will be added after completing the analysis.*

---

## 💡 Business Recommendations

Based on the analysis, businesses can consider the following strategies:

1. **Inventory Optimization:** Maintain sufficient inventory for high-demand products and avoid overstocking slow-moving products.

2. **Sales Strategy:** Focus marketing campaigns on products generating the highest revenue.

3. **Customer Retention:** Develop loyalty programs and targeted offers for high-value customers.

4. **Market Expansion:** Identify geographical markets with growth opportunities and improve sales strategies in those regions.

5. **Seasonal Planning:** Use monthly and quarterly sales trends to plan promotions and inventory requirements.

---

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Retail-Sales-EDA.git
```

### Step 2: Navigate to Project Directory

```bash
cd Retail-Sales-EDA
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Add the Dataset

Place the dataset inside the `data/` folder:

```text
data/b2b_invoices.csv
```

### Step 5: Open Jupyter Notebook

```bash
jupyter notebook
```

Open:

`notebooks/Retail_Sales_EDA.ipynb`

Run the notebook cells to reproduce the analysis.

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

- Perform advanced customer segmentation.
- Build sales forecasting models.
- Develop an interactive sales dashboard using Power BI.
- Apply machine learning techniques to predict customer purchasing behaviour.
- Automate sales reporting.

---

## 👩‍💻 Author

**DOLLY RAJ**

GitHub: [YOUR_GITHUB_USERNAME](https://github.com/YOUR_USERNAME)

---

## ⭐ Acknowledgement

This project was developed as part of a practical Data Analytics project to improve skills in Python, data cleaning, exploratory data analysis, statistical analysis, and data visualization.

If you find this project useful, consider giving it a ⭐ on GitHub!
