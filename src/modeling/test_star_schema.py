from pathlib import Path
import duckdb

PROJECT_DIR = Path(__file__).resolve().parents[2]

DATABASE_FILE = (
    PROJECT_DIR / "data" / "warehouse" / "ecommerce.duckdb"
)


def test_star_schema():
    connection = duckdb.connect(str(DATABASE_FILE), read_only=True)

    try:
        print("=== PENGUJIAN STAR SCHEMA ===")

        # 1. Memeriksa jumlah data fact_sales
        total_sales = connection.execute("""
            SELECT COUNT(*) FROM fact_sales
        """).fetchone()[0]

        print(f"Total fact_sales: {total_sales:,}")

        # 2. Memeriksa data penjualan
        sales_summary = connection.execute("""
            SELECT
                SUM(Quantity) AS TotalQuantity,
                SUM(Revenue) AS TotalRevenue
            FROM fact_sales
        """).fetchone()

        print(f"Total Quantity: {sales_summary[0]:,}")
        print(f"Total Revenue: £{sales_summary[1]:,.2f}")

        # 3. Memeriksa transaksi tanpa CustomerKey
        missing_customer = connection.execute("""
            SELECT COUNT(*)
            FROM fact_sales
            WHERE CustomerKey IS NULL
        """).fetchone()[0]

        print(
            f"Transaksi tanpa CustomerKey: {missing_customer:,}"
        )

        # 4. Analisis penjualan berdasarkan negara
        country_sales = connection.execute("""
            SELECT
                co.Country,
                SUM(f.Revenue) AS TotalRevenue
            FROM fact_sales f
            JOIN dim_country co
                ON f.CountryKey = co.CountryKey
            GROUP BY co.Country
            ORDER BY TotalRevenue DESC
            LIMIT 5
        """).fetchall()

        print("\n=== 5 NEGARA DENGAN REVENUE TERTINGGI ===")

        for country, revenue in country_sales:
            print(f"{country}: £{revenue:,.2f}")

        print("\nPengujian Star Schema selesai!")

    finally:
        connection.close()


if __name__ == "__main__":
    test_star_schema()