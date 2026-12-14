# Hasil Data Cleaning dan Transformation

## Tujuan
Melakukan pembersihan dan transformasi data berdasarkan aturan cleaning yang telah ditentukan.

## Langkah Pengerjaan
1. Membaca data hasil validasi dari `online_retail_valid.csv`.
2. Menyesuaikan tipe data setiap kolom.
3. Menghapus data duplikat berdasarkan kesamaan seluruh kolom transaksi.
4. Memisahkan transaksi pembatalan berdasarkan InvoiceNo yang diawali huruf C.
5. Memisahkan transaksi dengan Quantity negatif sebagai data retur.
6. Memisahkan data dengan UnitPrice negatif untuk pemeriksaan khusus.
7. Mengganti Description kosong dengan label `Unknown Description`.
8. Mempertahankan data dengan CustomerID kosong.
9. Menambahkan kolom Revenue menggunakan rumus Quantity × UnitPrice.
10. Menyimpan hasil cleaning ke dalam beberapa file CSV.

## Hasil Data Cleaning

| Keterangan | Jumlah |
|---|---:|
| Data awal | 541.909 |
| Duplikat dihapus | 5.268 |
| Data penjualan normal | 526.052 |
| Data retur | 1.336 |
| Data pembatalan | 9.251 |
| UnitPrice negatif | 2 |

Data penjualan normal memiliki 526.052 baris. Dari jumlah tersebut, terdapat 133.320 baris dengan CustomerID kosong. Data tersebut tetap dipertahankan untuk analisis umum, tetapi tidak digunakan dalam segmentasi pelanggan.

Kolom Revenue berhasil ditambahkan dan tidak ditemukan nilai kosong pada kolom tersebut.

## Output
Hasil proses cleaning disimpan pada folder `data/processed/cleaned/`, yaitu:
- `online_retail_cleaned.csv`
- `online_retail_returns.csv`
- `online_retail_cancellations.csv`
- `online_retail_negative_prices.csv`

## Kesimpulan
Proses data cleaning dan transformasi awal berhasil dilakukan. Data duplikat telah dihapus, transaksi retur dan pembatalan dipisahkan, serta kolom Revenue berhasil ditambahkan. Data penjualan normal selanjutnya dapat digunakan untuk proses pemodelan dan analisis.