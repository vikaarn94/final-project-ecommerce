
from pathlib import Path
import pandas as pd
import logging

# Menentukan lokasi proyek
PROJECT_DIR = Path(__file__).resolve().parents[2]

# Lokasi file input
INPUT_FILE = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "online_retail_valid.csv"
)

# Lokasi folder output
OUTPUT_DIR = PROJECT_DIR / "data" / "processed" / "cleaned"

# Pengaturan logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def clean_data():
    logging.info("Memulai proses data cleaning.")

    # Membaca data hasil validasi
    df = pd.read_csv(INPUT_FILE)

    logging.info(f"Jumlah data awal: {len(df)}")

    # Mengambil kolom asli dataset
    original_columns = [
        "InvoiceNo",
        "StockCode",
        "Description",
        "Quantity",
        "InvoiceDate",
        "UnitPrice",
        "CustomerID",
        "Country"
    ]

    df = df[original_columns].copy()

    # Menyesuaikan tipe data
    df["InvoiceNo"] = df["InvoiceNo"].astype("string")
    df["StockCode"] = df["StockCode"].astype("string")
    df["CustomerID"] = df["CustomerID"].astype("string")
    df["Country"] = df["Country"].astype("string")

    df["Quantity"] = pd.to_numeric(
        df["Quantity"], errors="coerce"
    )

    df["UnitPrice"] = pd.to_numeric(
        df["UnitPrice"], errors="coerce"
    )

    df["InvoiceDate"] = pd.to_datetime(
        df["InvoiceDate"], errors="coerce"
    )

    # Menghapus duplikasi berdasarkan seluruh kolom asli
    before_deduplication = len(df)

    df = df.drop_duplicates(
        subset=original_columns
    ).copy()

    duplicates_removed = before_deduplication - len(df)

    logging.info(
        f"Jumlah baris duplikat yang dihapus: {duplicates_removed}"
    )

    # Memisahkan transaksi pembatalan
    cancellation_mask = (
        df["InvoiceNo"].str.startswith("C", na=False)
    )

    cancellations = df[cancellation_mask].copy()
    remaining = df[~cancellation_mask].copy()

    # Memisahkan transaksi dengan Quantity negatif
    returns_mask = remaining["Quantity"] < 0

    returns = remaining[returns_mask].copy()
    remaining = remaining[~returns_mask].copy()

    # Memisahkan data dengan UnitPrice negatif
    negative_price_mask = remaining["UnitPrice"] < 0

    negative_prices = remaining[negative_price_mask].copy()
    sales = remaining[~negative_price_mask].copy()

    # Menandai Description kosong tanpa menghapus baris
    sales["Description"] = sales["Description"].fillna(
        "Unknown Description"
    )

    # Menambahkan kolom pendapatan
    sales["Revenue"] = (
        sales["Quantity"] * sales["UnitPrice"]
    )

    # Membuat folder output
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Menyimpan setiap hasil pemisahan
    sales.to_csv(
        OUTPUT_DIR / "online_retail_cleaned.csv",
        index=False
    )

    returns.to_csv(
        OUTPUT_DIR / "online_retail_returns.csv",
        index=False
    )

    cancellations.to_csv(
        OUTPUT_DIR / "online_retail_cancellations.csv",
        index=False
    )

    negative_prices.to_csv(
        OUTPUT_DIR / "online_retail_negative_prices.csv",
        index=False
    )

    # Ringkasan hasil
    logging.info("===== RINGKASAN DATA CLEANING =====")
    logging.info(f"Data penjualan normal: {len(sales)}")
    logging.info(f"Data retur: {len(returns)}")
    logging.info(f"Data pembatalan: {len(cancellations)}")
    logging.info(f"UnitPrice negatif: {len(negative_prices)}")
    logging.info(f"Duplikat dihapus: {duplicates_removed}")
    logging.info("Proses data cleaning selesai.")


if __name__ == "__main__":
    clean_data()
