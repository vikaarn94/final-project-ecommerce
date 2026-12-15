from pathlib import Path

import duckdb
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# 1. DATABASE CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[2]

DB_PATH = BASE_DIR / "data" / "warehouse" / "ecommerce.duckdb"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

con = duckdb.connect(str(DB_PATH), read_only=True)


# ==========================================
# 2. HELPER FUNCTIONS
# ==========================================

def get_columns(table_name):
    result = con.execute(
        f"DESCRIBE SELECT * FROM {table_name}"
    ).fetchdf()

    return result["column_name"].tolist()


def find_column(columns, candidates, table_name):
    lookup = {col.lower(): col for col in columns}

    for candidate in candidates:
        if candidate.lower() in lookup:
            return lookup[candidate.lower()]

    raise ValueError(
        f"Column not found in {table_name}. "
        f"Available columns: {columns}"
    )


def save_chart(filename):
    plt.tight_layout()
    plt.savefig(REPORT_DIR / filename, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"Chart saved: reports/{filename}")


# ==========================================
# 3. READ TABLE STRUCTURES
# ==========================================

fact_cols = get_columns("fact_sales")
date_cols = get_columns("dim_date")
product_cols = get_columns("dim_product")
country_cols = get_columns("dim_country")
customer_cols = get_columns("dim_customer")

date_key = find_column(fact_cols, ["DateKey"], "fact_sales")
product_key = find_column(fact_cols, ["ProductKey"], "fact_sales")
country_key = find_column(fact_cols, ["CountryKey"], "fact_sales")
customer_key = find_column(fact_cols, ["CustomerKey"], "fact_sales")

quantity_col = find_column(fact_cols, ["Quantity"], "fact_sales")
revenue_col = find_column(fact_cols, ["Revenue"], "fact_sales")

date_dim_key = find_column(date_cols, ["DateKey"], "dim_date")
date_col = find_column(
    date_cols,
    ["InvoiceDate", "Date", "FullDate"],
    "dim_date"
)

product_dim_key = find_column(
    product_cols, ["ProductKey"], "dim_product"
)
product_name = find_column(
    product_cols, ["Description", "ProductName"], "dim_product"
)

country_dim_key = find_column(
    country_cols, ["CountryKey"], "dim_country"
)
country_name = find_column(
    country_cols, ["Country", "CountryName"], "dim_country"
)

customer_dim_key = find_column(
    customer_cols, ["CustomerKey"], "dim_customer"
)
customer_name = find_column(
    customer_cols, ["CustomerID"], "dim_customer"
)


# ==========================================
# 4. SALES PERFORMANCE ANALYSIS
# Monthly Revenue Trend
# ==========================================

monthly_sales = con.execute(f"""
    SELECT
        DATE_TRUNC('month', CAST(d."{date_col}" AS DATE)) AS month,
        SUM(f."{revenue_col}") AS revenue
    FROM fact_sales f
    JOIN dim_date d
        ON f."{date_key}" = d."{date_dim_key}"
    GROUP BY 1
    ORDER BY 1
""").fetchdf()

plt.figure(figsize=(12, 6))
plt.plot(
    monthly_sales["month"],
    monthly_sales["revenue"],
    marker="o"
)

plt.title("Monthly Sales Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=45)
plt.grid(True)

save_chart("monthly_sales.png")


# ==========================================
# 5. PRODUCT ANALYSIS
# Top 10 Products by Revenue
# ==========================================

top_products = con.execute(f"""
    SELECT
        p."{product_name}" AS product,
        SUM(f."{revenue_col}") AS revenue
    FROM fact_sales f
    JOIN dim_product p
        ON f."{product_key}" = p."{product_dim_key}"
    GROUP BY 1
    ORDER BY revenue DESC
    LIMIT 10
""").fetchdf()

plt.figure(figsize=(12, 7))
plt.barh(
    top_products["product"].astype(str)[::-1],
    top_products["revenue"][::-1]
)

plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue (£)")
plt.ylabel("Product")

save_chart("top_products.png")


# ==========================================
# 6. COUNTRY ANALYSIS
# Top 10 Countries by Revenue
# ==========================================

top_countries = con.execute(f"""
    SELECT
        c."{country_name}" AS country,
        SUM(f."{revenue_col}") AS revenue
    FROM fact_sales f
    JOIN dim_country c
        ON f."{country_key}" = c."{country_dim_key}"
    GROUP BY 1
    ORDER BY revenue DESC
    LIMIT 10
""").fetchdf()

plt.figure(figsize=(10, 6))
plt.barh(
    top_countries["country"][::-1],
    top_countries["revenue"][::-1]
)

plt.title("Top 10 Countries by Revenue")
plt.xlabel("Revenue (£)")
plt.ylabel("Country")

save_chart("sales_by_country.png")


# ==========================================
# 7. CUSTOMER ANALYSIS
# Top 10 Customers by Revenue
# ==========================================

top_customers = con.execute(f"""
    SELECT
        c."{customer_name}" AS customer,
        SUM(f."{revenue_col}") AS revenue
    FROM fact_sales f
    JOIN dim_customer c
        ON f."{customer_key}" = c."{customer_dim_key}"
    WHERE c."{customer_name}" IS NOT NULL
    GROUP BY 1
    ORDER BY revenue DESC
    LIMIT 10
""").fetchdf()

plt.figure(figsize=(10, 6))
plt.barh(
    top_customers["customer"].astype(str)[::-1],
    top_customers["revenue"][::-1]
)

plt.title("Top 10 Customers by Revenue")
plt.xlabel("Revenue (£)")
plt.ylabel("Customer ID")

save_chart("top_customers.png")


# ==========================================
# 8. CLOSE DATABASE
# ==========================================

con.close()

print("\nAll analytics charts have been generated successfully.")
