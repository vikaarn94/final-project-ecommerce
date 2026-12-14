
import pandas as pd
import matplotlib.pyplot as plt

# Membaca dataset
df = pd.read_excel("data/raw/Online Retail.xlsx")

# Membuat 3 grafik dalam satu file

# 1. Jumlah transaksi per negara (10 negara teratas)
country_data = df["Country"].value_counts().head(10)

plt.figure(figsize=(10, 5))
country_data.plot(kind="bar")
plt.title("Top 10 Negara Berdasarkan Jumlah Baris Transaksi")
plt.xlabel("Negara")
plt.ylabel("Jumlah Baris")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("data/sample/eda_negara.png")
plt.close()

# 2. Distribusi Quantity
plt.figure(figsize=(10, 5))
df["Quantity"].hist(bins=50)
plt.title("Distribusi Quantity")
plt.xlabel("Quantity")
plt.ylabel("Frekuensi")
plt.tight_layout()
plt.savefig("data/sample/eda_quantity.png")
plt.close()

# 3. Jumlah transaksi per bulan
monthly = df.copy()
monthly["Month"] = monthly["InvoiceDate"].dt.to_period("M").astype(str)

monthly_data = monthly.groupby("Month")["InvoiceNo"].nunique()

plt.figure(figsize=(12, 5))
monthly_data.plot(kind="line", marker="o")
plt.title("Jumlah Invoice per Bulan")
plt.xlabel("Bulan")
plt.ylabel("Jumlah Invoice")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("data/sample/eda_bulanan.png")
plt.close()

print("Visualisasi EDA berhasil dibuat!")
print("File tersimpan di data/sample/")
