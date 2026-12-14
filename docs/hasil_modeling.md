# Hasil Data Modeling dan Analytical Storage

## 1. Tujuan

Tahap ini bertujuan membangun analytical storage
menggunakan DuckDB dan menerapkan konsep Star Schema
untuk mendukung analisis penjualan.

## 2. Database

- Database: DuckDB
- Nama database: ecommerce.duckdb
- Lokasi: data/warehouse/ecommerce.duckdb
- Tabel staging: staging_sales
- Jumlah data staging: 526.052 baris

## 3. Struktur Star Schema

Star Schema terdiri dari satu tabel fakta dan empat
tabel dimensi.

### Tabel Fakta

fact_sales:
- FactSalesKey
- InvoiceNo
- CustomerKey
- ProductKey
- DateKey
- CountryKey
- Quantity
- UnitPrice
- Revenue

Grain tabel: satu baris mewakili satu baris transaksi
penjualan dari data hasil cleaning.

### Tabel Dimensi

1. dim_customer: informasi pelanggan.
2. dim_product: informasi produk.
3. dim_date: informasi tanggal transaksi.
4. dim_country: informasi negara.

## 4. Jumlah Data Setiap Tabel

| Tabel | Jumlah Baris |
|---|---:|
| dim_customer | 4.339 |
| dim_product | 3.941 |
| dim_date | 305 |
| dim_country | 38 |
| fact_sales | 526.052 |

## 5. Hasil Pengujian

Pengujian dilakukan melalui script:
src/modeling/test_star_schema.py

Hasil pengujian:
- Total fact_sales: 526.052 baris
- Total Quantity: 5.645.017
- Total Revenue: GBP 10.642.110,80
- Transaksi tanpa CustomerKey: 133.320

Transaksi tanpa CustomerKey tetap dipertahankan
karena data CustomerID pada sumber dataset tidak
selalu tersedia.

## 6. Lima Negara dengan Revenue Tertinggi

| Negara | Total Revenue (GBP) |
|---|---:|
| United Kingdom | 9.001.744,09 |
| Netherlands | 285.446,34 |
| EIRE | 283.140,52 |
| Germany | 228.678,40 |
| France | 209.625,37 |

## 7. Kesimpulan

Tahap Data Modeling dan Analytical Storage berhasil
dilaksanakan menggunakan DuckDB.

Data hasil cleaning berhasil dimuat ke tabel staging
dan dimodelkan menjadi Star Schema yang terdiri dari
fact_sales dan empat tabel dimensi.

Pengujian menunjukkan bahwa seluruh 526.052 baris
penjualan berhasil dipertahankan dalam tabel fakta.

Database ini selanjutnya dapat digunakan untuk
proses analisis penjualan dan segmentasi pelanggan.