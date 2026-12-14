from pathlib import Path
import duckdb

# Menentukan lokasi proyek
PROJECT_DIR = Path(__file__).resolve().parents[2]

# Menentukan lokasi database
DATABASE_DIR = PROJECT_DIR / "data" / "warehouse"
DATABASE_FILE = DATABASE_DIR / "ecommerce.duckdb"

def create_database():
    # Membuat folder database jika belum tersedia
    DATABASE_DIR.mkdir(parents=True, exist_ok=True)

    # Membuat atau membuka database DuckDB
    connection = duckdb.connect(str(DATABASE_FILE))

    # Membuat tabel untuk menyimpan data hasil cleaning
    connection.execute("""
        CREATE TABLE IF NOT EXISTS staging_sales (
            InvoiceNo VARCHAR,
            StockCode VARCHAR,
            Description VARCHAR,
            Quantity INTEGER,
            InvoiceDate TIMESTAMP,
            UnitPrice DOUBLE,
            CustomerID VARCHAR,
            Country VARCHAR,
            Revenue DOUBLE
        )
    """)

    connection.close()

    print("Database DuckDB berhasil dibuat!")
    print(f"Lokasi database: {DATABASE_FILE}")

if __name__ == "__main__":
    create_database()
