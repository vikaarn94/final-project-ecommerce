from pathlib import Path
import duckdb

PROJECT_DIR = Path(__file__).resolve().parents[1]
DATABASE_FILE = PROJECT_DIR / "data" / "warehouse" / "ecommerce.duckdb"


def test_fact_sales_row_count():
    with duckdb.connect(str(DATABASE_FILE), read_only=True) as conn:
        total = conn.execute(
            "SELECT COUNT(*) FROM fact_sales"
        ).fetchone()[0]

        assert total == 526052


def test_sales_measures_are_valid():
    with duckdb.connect(str(DATABASE_FILE), read_only=True) as conn:
        quantity, revenue = conn.execute("""
            SELECT SUM(Quantity), SUM(Revenue)
            FROM fact_sales
        """).fetchone()

        assert quantity > 0
        assert revenue > 0


def test_dimension_tables_are_not_empty():
    with duckdb.connect(str(DATABASE_FILE), read_only=True) as conn:
        tables = [
            "dim_customer",
            "dim_product",
            "dim_date",
            "dim_country",
        ]

        for table in tables:
            total = conn.execute(
                f"SELECT COUNT(*) FROM {table}"
            ).fetchone()[0]

            assert total > 0, f"{table} kosong"


def test_country_key_relationship():
    with duckdb.connect(str(DATABASE_FILE), read_only=True) as conn:
        unmatched = conn.execute("""
            SELECT COUNT(*)
            FROM fact_sales f
            LEFT JOIN dim_country d
                ON f.CountryKey = d.CountryKey
            WHERE d.CountryKey IS NULL
        """).fetchone()[0]

        assert unmatched == 0
