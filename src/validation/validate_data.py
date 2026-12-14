
from pathlib import Path
import pandas as pd
import logging

# ==========================================
# 1. KONFIGURASI
# ==========================================

PROJECT_DIR = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "online_retail_ingested.csv"
)

OUTPUT_DIR = PROJECT_DIR / "data" / "processed"
QUARANTINE_DIR = OUTPUT_DIR / "quarantine"

VALID_FILE = OUTPUT_DIR / "online_retail_valid.csv"
INVALID_FILE = QUARANTINE_DIR / "online_retail_invalid.csv"

EXPECTED_COLUMNS = [
    "InvoiceNo",
    "StockCode",
    "Description",
    "Quantity",
    "InvoiceDate",
    "UnitPrice",
    "CustomerID",
    "Country"
]

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ==========================================
# 2. VALIDASI STRUKTUR
# ==========================================

def validate_structure(df):

    missing_columns = [
        col for col in EXPECTED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Kolom wajib tidak ditemukan: {missing_columns}"
        )

    logging.info("Struktur kolom sesuai Data Contract.")

# ==========================================
# 3. VALIDASI KUALITAS DATA
# ==========================================

def check_data_quality(df):

    logging.info("Memulai pemeriksaan kualitas data.")

    # Simpan data asli untuk pemeriksaan
    df = df.copy()

    # Pastikan kolom identitas berupa string
    for col in ["InvoiceNo", "StockCode", "CustomerID", "Country"]:
        df[col] = df[col].astype("string")

    # Konversi tipe data
    df["Quantity"] = pd.to_numeric(
        df["Quantity"], errors="coerce"
    )

    df["UnitPrice"] = pd.to_numeric(
        df["UnitPrice"], errors="coerce"
    )

    df["InvoiceDate"] = pd.to_datetime(
        df["InvoiceDate"], errors="coerce"
    )

    # Penampung alasan data invalid dan peringatan
    invalid_reasons = pd.Series("", index=df.index, dtype="string")
    warning_reasons = pd.Series("", index=df.index, dtype="string")

    # Fungsi untuk menambahkan alasan
    def add_reason(series, condition, reason):
        series.loc[condition] = (
            series.loc[condition]
            .apply(lambda x: f"{x}; {reason}" if x else reason)
        )

    # --------------------------------------
    # A. Aturan wajib (invalid)
    # --------------------------------------

    required_columns = [
        "InvoiceNo",
        "StockCode",
        "Quantity",
        "InvoiceDate",
        "UnitPrice",
        "Country"
    ]

    for col in required_columns:
        condition = df[col].isna() | (
            df[col].astype("string").str.strip().eq("").fillna(False)
        )
        add_reason(
            invalid_reasons,
            condition,
            f"{col} kosong atau tidak valid"
        )

    # Quantity harus berupa bilangan bulat
    quantity_not_integer = (
        df["Quantity"].notna()
        & (df["Quantity"] % 1 != 0)
    )

    add_reason(
        invalid_reasons,
        quantity_not_integer,
        "Quantity bukan bilangan bulat"
    )

    # --------------------------------------
    # B. Aturan peringatan (warning)
    # --------------------------------------

    add_reason(
        warning_reasons,
        df["Description"].isna()
        | df["Description"].astype("string").str.strip().eq("").fillna(False),
        "Description kosong"
    )

    add_reason(
        warning_reasons,
        df["CustomerID"].isna(),
        "CustomerID kosong"
    )

    add_reason(
        warning_reasons,
        df["InvoiceNo"].str.startswith("C", na=False),
        "Transaksi pembatalan"
    )

    add_reason(
        warning_reasons,
        df["Quantity"] < 0,
        "Quantity negatif, perlu pemeriksaan retur"
    )

    add_reason(
        warning_reasons,
        df["UnitPrice"] < 0,
        "UnitPrice negatif, perlu pemeriksaan"
    )

    # Duplikat ditandai, tidak langsung dihapus
    duplicate_condition = df.duplicated(
        keep=False,
        subset=EXPECTED_COLUMNS
    )

    add_reason(
        warning_reasons,
        duplicate_condition,
        "Baris duplikat"
    )

    # Simpan alasan pada kolom terpisah
    df["validation_status"] = "valid"
    df["invalid_reason"] = invalid_reasons
    df["warning_reason"] = warning_reasons

    df.loc[
        invalid_reasons.ne(""),
        "validation_status"
    ] = "invalid"

    df.loc[
        (invalid_reasons.eq(""))
        & warning_reasons.ne(""),
        "validation_status"
    ] = "valid_with_warning"

    return df

# ==========================================
# 4. PROSES VALIDASI UTAMA
# ==========================================

def validate_data():

    logging.info("Memulai proses validasi.")

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"File input tidak ditemukan: {INPUT_FILE}"
        )

    df = pd.read_csv(INPUT_FILE)

    logging.info(f"Jumlah baris awal: {len(df)}")
    logging.info(f"Jumlah kolom awal: {len(df.columns)}")

    validate_structure(df)

    df = check_data_quality(df)

    # Pisahkan data berdasarkan status
    valid_data = df[
        df["validation_status"] != "invalid"
    ].copy()

    invalid_data = df[
        df["validation_status"] == "invalid"
    ].copy()

    # Membuat folder output
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    QUARANTINE_DIR.mkdir(parents=True, exist_ok=True)

    # Simpan hasil validasi
    valid_data.to_csv(VALID_FILE, index=False)
    invalid_data.to_csv(INVALID_FILE, index=False)

    # Ringkasan hasil
    logging.info("===== RINGKASAN VALIDASI =====")
    logging.info(f"Total data: {len(df)}")
    logging.info(f"Data valid: {len(valid_data)}")
    logging.info(f"Data invalid: {len(invalid_data)}")
    logging.info(
        f"Data valid dengan peringatan: "
        f"{(valid_data['validation_status'] == 'valid_with_warning').sum()}"
    )

    logging.info(f"File valid: {VALID_FILE}")
    logging.info(f"File quarantine: {INVALID_FILE}")

    logging.info("Proses validasi selesai.")

    return valid_data, invalid_data


if __name__ == "__main__":
    validate_data()
