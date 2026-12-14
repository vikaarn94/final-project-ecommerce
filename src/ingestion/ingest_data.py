
from pathlib import Path
import pandas as pd
import logging

# Menentukan lokasi project
PROJECT_DIR = Path(__file__).resolve().parents[2]

# Lokasi file sumber dan hasil ingestion
SOURCE_FILE = PROJECT_DIR / "data" / "raw" / "Online Retail.xlsx"
OUTPUT_DIR = PROJECT_DIR / "data" / "processed"
OUTPUT_FILE = OUTPUT_DIR / "online_retail_ingested.csv"

# Pengaturan logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def ingest_data():
    try:
        logging.info("Memulai proses ingestion data.")

        if not SOURCE_FILE.exists():
            raise FileNotFoundError(
                f"File sumber tidak ditemukan: {SOURCE_FILE}"
            )

        # Membaca dataset Excel
        df = pd.read_excel(SOURCE_FILE)

        # Membuat folder output jika belum tersedia
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

        # Menyimpan hasil ingestion
        df.to_csv(OUTPUT_FILE, index=False)

        logging.info("Ingestion berhasil.")
        logging.info(f"Jumlah baris: {len(df)}")
        logging.info(f"Jumlah kolom: {len(df.columns)}")
        logging.info(f"File output: {OUTPUT_FILE}")

    except Exception:
        logging.exception("Proses ingestion gagal.")
        raise


if __name__ == "__main__":
    ingest_data()
