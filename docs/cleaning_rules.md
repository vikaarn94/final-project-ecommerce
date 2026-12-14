# Cleaning Rules — Online Retail Dataset

## 1. Penanganan CustomerID Kosong
Data dengan CustomerID kosong tetap dipertahankan dalam dataset umum. Namun, data tersebut tidak digunakan dalam proses segmentasi pelanggan karena identitas pelanggan tidak tersedia.

## 2. Penanganan Quantity Negatif
Data dengan Quantity negatif dipisahkan sebagai transaksi retur atau transaksi yang memerlukan pemeriksaan lebih lanjut. Data tersebut tidak dihitung sebagai penjualan normal.

## 3. Penanganan Data Duplikat
Data duplikat diperiksa berdasarkan kesamaan seluruh kolom transaksi. Baris duplikat dihapus untuk menghindari pencatatan transaksi ganda.

## 4. Penanganan Transaksi Pembatalan
Transaksi dengan InvoiceNo yang diawali huruf C dipisahkan dari transaksi penjualan normal dan disimpan untuk kebutuhan analisis khusus.

## 5. Penanganan Description Kosong
Data dengan Description kosong tetap dipertahankan. Nilai kosong akan ditandai agar dapat diketahui pada proses analisis berikutnya.

## 6. Penanganan UnitPrice Negatif
Data dengan UnitPrice negatif dipisahkan untuk pemeriksaan lebih lanjut dan tidak digunakan sebagai harga penjualan normal.

## 7. Penanganan Data untuk Analisis
Data penjualan normal digunakan untuk analisis pendapatan dan segmentasi pelanggan. Data retur dan pembatalan tetap disimpan secara terpisah agar informasi transaksi tidak hilang.