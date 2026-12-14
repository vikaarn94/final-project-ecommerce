from pathlib import Path
import duckdb

# Menentukan lokasi proyek
PROJECT_DIR = Path(__file__).resolve().parents[2]

# Lokasi database DuckDB
DATABASE_FILE = PROJECT_DIR / "data" / "warehouse" / "ecommerce.duckdb"

# Lokasi data hasil cleaning
CSV_FILE = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "cleaned"
    / "online_retail_cleaned.csv"
)


def load_staging():
    # Memastikan file CSV tersedia
    if not CSV_FILE.exists():
        raise FileNotFoundError(f"File tidak ditemukan: {CSV_FILE}")

    # Membuka database
    connection = duckdb.connect(str(DATABASE_FILE))

    try:
        # Memasukkan data CSV ke tabel staging_sales
        connection.execute(
            """
            CREATE OR REPLACE TABLE staging_sales AS
            SELECT
                CAST(InvoiceNo AS VARCHAR) AS InvoiceNo,
                CAST(StockCode AS VARCHAR) AS StockCode,
                CAST(Description AS VARCHAR) AS Description,
                CAST(Quantity AS INTEGER) AS Quantity,
                CAST(InvoiceDate AS TIMESTAMP) AS InvoiceDate,
                CAST(UnitPrice AS DOUBLE) AS UnitPrice,
                CAST(CustomerID AS VARCHAR) AS CustomerID,
                CAST(Country AS VARCHAR) AS Country,
                CAST(Revenue AS DOUBLE) AS Revenue
            FROM read_csv_auto(?, all_varchar = true)
            """,
            [str(CSV_FILE)]
        )

        # Menghitung jumlah data yang berhasil dimuat
        total_rows = connection.execute(
            "SELECT COUNT(*) FROM staging_sales"
        ).fetchone()[0]

        print("Data berhasil dimasukkan ke DuckDB!")
        print(f"Jumlah baris: {total_rows:,}")
        print("Nama tabel: staging_sales")

    finally:
        connection.close()


if __name__ == "__main__":
    load_staging()