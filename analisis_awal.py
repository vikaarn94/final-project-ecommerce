
import pandas as pd

file_path = "data/raw/Online Retail.xlsx"
df = pd.read_excel(file_path)

print("=== INFORMASI DATASET ===")
print("Jumlah baris:", df.shape[0])
print("Jumlah kolom:", df.shape[1])

print("\n=== MISSING VALUES ===")
print(df.isnull().sum())

print("\n=== DATA DUPLIKAT ===")
print("Jumlah duplikat:", df.duplicated().sum())

print("\n=== STATISTIK DESKRIPTIF ===")
print(df.describe())

print("\n=== TRANSAKSI PEMBATALAN ===")
cancelled = df[df["InvoiceNo"].astype(str).str.startswith("C")]
print("Jumlah transaksi pembatalan:", len(cancelled))

print("\n=== JUMLAH NEGARA ===")
print("Jumlah negara:", df["Country"].nunique())

print("\n=== PERIODE TRANSAKSI ===")
print("Tanggal awal:", df["InvoiceDate"].min())
print("Tanggal akhir:", df["InvoiceDate"].max())
