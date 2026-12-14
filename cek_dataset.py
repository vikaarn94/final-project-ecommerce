import pandas as pd
from pathlib import Path

# Lokasi dataset
file_path = Path("data/raw/Online Retail.xlsx")

# Periksa apakah file tersedia
if not file_path.exists():
    print("Dataset tidak ditemukan!")
else:
    print("Dataset berhasil ditemukan.")

    # Membaca dataset Excel
    df = pd.read_excel(file_path)

    # Informasi awal dataset
    print("\n=== INFORMASI DATASET ===")
    print("Jumlah baris:", df.shape[0])
    print("Jumlah kolom:", df.shape[1])
    
    print("\n=== NAMA KOLOM ===")
    print(df.columns.tolist())

    print("\n=== 5 DATA PERTAMA ===")
    print(df.head())

    print("\n=== TIPE DATA ===")
    print(df.dtypes)

    # Membuat sampel 20.000 baris
    sample = df.sample(
        n=min(20000, len(df)),
        random_state=42
    )

    # Simpan sampel sebagai CSV
    output_path = Path("data/sample/online_retail_sample.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    sample.to_csv(output_path, index=False)

    print("\nSampel berhasil disimpan!")
    print("Lokasi:", output_path)
