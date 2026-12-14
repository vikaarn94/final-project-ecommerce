from pathlib import Path
import duckdb

PROJECT_DIR = Path(__file__).resolve().parents[2]

DATABASE_FILE = (
    PROJECT_DIR / "data" / "warehouse" / "ecommerce.duckdb"
)


def create_star_schema():
    connection = duckdb.connect(str(DATABASE_FILE))

    try:
        # 1. Tabel dimensi pelanggan
        connection.execute("""
            CREATE OR REPLACE TABLE dim_customer AS
            SELECT
                ROW_NUMBER() OVER (
                    ORDER BY CustomerID
                ) AS CustomerKey,
                CustomerID
            FROM (
                SELECT DISTINCT CustomerID
                FROM staging_sales
                WHERE CustomerID IS NOT NULL
            ) customers
        """)

        # 2. Tabel dimensi produk
        connection.execute("""
            CREATE OR REPLACE TABLE dim_product AS
            SELECT
                ROW_NUMBER() OVER (
                    ORDER BY StockCode
                ) AS ProductKey,
                StockCode,
                MAX(Description) AS Description
            FROM staging_sales
            GROUP BY StockCode
        """)

        # 3. Tabel dimensi tanggal
        connection.execute("""
            CREATE OR REPLACE TABLE dim_date AS
            SELECT
                CAST(
                    STRFTIME(FullDate, '%Y%m%d')
                    AS INTEGER
                ) AS DateKey,
                FullDate,
                YEAR(FullDate) AS Year,
                QUARTER(FullDate) AS Quarter,
                MONTH(FullDate) AS Month,
                DAY(FullDate) AS Day
            FROM (
                SELECT DISTINCT
                    CAST(InvoiceDate AS DATE) AS FullDate
                FROM staging_sales
            ) dates
        """)

        # 4. Tabel dimensi negara
        connection.execute("""
            CREATE OR REPLACE TABLE dim_country AS
            SELECT
                ROW_NUMBER() OVER (
                    ORDER BY Country
                ) AS CountryKey,
                Country
            FROM (
                SELECT DISTINCT Country
                FROM staging_sales
            ) countries
        """)

        # 5. Tabel fakta penjualan
        connection.execute("""
            CREATE OR REPLACE TABLE fact_sales AS
            SELECT
                ROW_NUMBER() OVER (
                    ORDER BY s.InvoiceNo, s.StockCode,
                             s.InvoiceDate
                ) AS FactSalesKey,
                s.InvoiceNo,
                c.CustomerKey,
                p.ProductKey,
                d.DateKey,
                co.CountryKey,
                s.Quantity,
                s.UnitPrice,
                s.Revenue
            FROM staging_sales s
            LEFT JOIN dim_customer c
                ON s.CustomerID = c.CustomerID
            LEFT JOIN dim_product p
                ON s.StockCode = p.StockCode
            LEFT JOIN dim_date d
                ON CAST(s.InvoiceDate AS DATE) = d.FullDate
            LEFT JOIN dim_country co
                ON s.Country = co.Country
        """)

        # Menampilkan jumlah data setiap tabel
        tables = [
            "dim_customer",
            "dim_product",
            "dim_date",
            "dim_country",
            "fact_sales"
        ]

        print("Star Schema berhasil dibuat!")

        for table in tables:
            total = connection.execute(
                f"SELECT COUNT(*) FROM {table}"
            ).fetchone()[0]

            print(f"{table}: {total:,} baris")

    finally:
        connection.close()


if __name__ == "__main__":
    create_star_schema()