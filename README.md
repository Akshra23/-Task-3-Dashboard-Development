# 📊 Task 3 – Dashboard Development

**CodTech IT Solutions | Data Analytics Internship**

---

## 🏢 Internship Details

| Field | Details |
|---|---|
| **Company** | CODTECH IT Solutions Pvt. Ltd. |
| **Intern Name** | Akshra |
| **Intern ID** | CTISO5S9 |
| **Domain** | Data Analytics |
| **Task** | Task 3 — Dashboard Development |
| **Duration** | 4 Weeks |
| **Mentor** | Neela Santhosh Kumar |

---

## 📌 Objective

Create an interactive dashboard using **Python Dash** to visualize a retail sales dataset and deliver actionable business insights.

---

## 🗂️ Project Structure

```
Task-3-Dashboard-Development/
│
├── app.py              # Main Dash application (dashboard code)
├── sales_data.csv      # Dataset used for visualization
└── README.md           # Project documentation
```

---

## 📁 Dataset – `sales_data.csv`

A simulated retail sales dataset containing **100 records** across the year 2024.

| Column     | Description                          |
|------------|--------------------------------------|
| Order_ID   | Unique order identifier              |
| Date       | Order date (YYYY-MM-DD)              |
| Category   | Product category (Electronics, Furniture, Clothing) |
| Product    | Product name                         |
| Region     | Sales region (North, South, East, West) |
| Sales      | Revenue generated (₹)               |
| Quantity   | Number of units sold                 |
| Profit     | Profit earned (₹)                   |
| Discount   | Discount applied (0.00 – 0.10)      |

---

## 📊 Dashboard Features

### 🔢 KPI Cards
- **Total Sales** – Sum of all sales revenue
- **Total Profit** – Sum of all profit
- **Total Orders** – Count of orders
- **Average Discount** – Mean discount rate applied

### 📈 Charts
| Chart | Type | Insight |
|-------|------|---------|
| Monthly Sales Trend | Line Chart | Sales performance over time |
| Sales by Category | Bar Chart | Which category earns the most |
| Sales by Region | Donut Pie Chart | Regional contribution |
| Sales vs Profit | Bubble Scatter | Relationship between sales, profit, and quantity |

### 🏆 Top 10 Products Table
- Shows the highest-revenue products ranked in a styled table.

### 🎛️ Interactive Filters
- **Category** dropdown
- **Region** dropdown
- **Date Range** picker
- All charts and KPIs update dynamically based on selections.

---

## 🛠️ Technologies Used

| Tool | Purpose |
|------|---------|
| Python 3.14.5 | Programming language |
| Dash | Web dashboard framework |
| Plotly | Interactive chart library |
| Pandas | Data manipulation |

---

## ⚙️ How to Run

### Step 1 – Install dependencies

```bash
pip install dash plotly pandas
```

### Step 2 – Place files in the same folder

Make sure `app.py` and `sales_data.csv` are in the **same directory**.

### Step 3 – Run the app

```bash
python app.py
```

### Step 4 – Open in browser

Visit: [http://127.0.0.1:8050](http://127.0.0.1:8050)

---

## 💡 Key Insights from Dashboard

1. **Electronics** is the top-performing category in terms of both sales and profit.
2. **Q4 (Oct–Dec)** shows a consistent sales peak — ideal for promotional campaigns.
3. The **North region** leads in total orders; **West** shows higher average order values.
4. **Laptops and Sofas** are the highest revenue-generating products.
5. Products with **zero discount** (Clothing) maintain better profit margins.

---

## 📸 Dashboard Preview

> Run the app locally to view the full interactive dashboard with dark theme, filters, and live charts.

---

## 👤 Author

**Internship:** CodTech IT Solutions Private Limited  
**Domain:** Data Analytics  
**Task:** Task 3 – Dashboard Development  
**Tool Used:** Python Dash + Plotly  

---

*Completion certificate will be issued on internship end date.*
