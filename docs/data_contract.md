# Data Contract — Online Retail Dataset

## 1. Tujuan

Data contract ini dibuat untuk menetapkan struktur, tipe data, dan aturan kualitas data pada dataset Online Retail yang digunakan dalam proyek End-to-End Data Processing Workflow.

Dokumen ini menjadi acuan dalam proses ingestion, validation, cleaning, dan transformation.

## 2. Sumber Data

- Nama dataset: Online Retail
- Sumber: UCI Machine Learning Repository
- Format sumber: Excel (.xlsx)
- Periode data: 1 Desember 2010 – 9 Desember 2011
- Mata uang: Pound Sterling (GBP)

Sumber: https://archive.ics.uci.edu/dataset/352/online+retail

## 3. Struktur dan Tipe Data

| No. | Nama Kolom | Tipe Data | Nullable | Keterangan |
|---|---|---|---|---|
| 1 | InvoiceNo | String | Tidak | Nomor faktur transaksi |
| 2 | StockCode | String | Tidak | Kode produk |
| 3 | Description | String | Ya | Deskripsi produk |
| 4 | Quantity | Integer | Tidak | Jumlah barang |
| 5 | InvoiceDate | Datetime | Tidak | Tanggal dan waktu transaksi |
| 6 | UnitPrice | Decimal | Tidak | Harga satuan barang |
| 7 | CustomerID | String | Ya | Identitas pelanggan |
| 8 | Country | String | Tidak | Negara pelanggan |

Catatan: CustomerID diperlakukan sebagai string karena merupakan identitas, bukan nilai untuk perhitungan matematika. Nilai kosong tetap diperbolehkan.

## 4. Aturan Kualitas Data

### 4.1 Kelengkapan Data

- InvoiceNo harus tersedia.
- StockCode harus tersedia.
- InvoiceDate harus tersedia.
- Quantity harus tersedia.
- UnitPrice harus tersedia.
- Country harus tersedia.
- Description boleh kosong, tetapi harus ditandai.
- CustomerID boleh kosong, tetapi harus ditandai.

### 4.2 Validitas Data

- InvoiceDate harus dapat dibaca sebagai tanggal dan waktu.
- Quantity harus berupa bilangan bulat.
- UnitPrice harus berupa nilai numerik.
- InvoiceNo yang diawali huruf C harus diidentifikasi sebagai transaksi pembatalan.
- Quantity negatif harus ditandai untuk pemeriksaan lebih lanjut.
- UnitPrice negatif harus ditandai untuk pemeriksaan lebih lanjut.

### 4.3 Keunikan Data

- Baris yang teridentifikasi sebagai duplikat harus diperiksa.
- Data duplikat tidak boleh langsung dihapus tanpa pemeriksaan.

## 5. Penanganan Data Bermasalah

| Kondisi | Penanganan |
|---|---|
| Description kosong | Ditandai sebagai data tidak lengkap |
| CustomerID kosong | Tetap dipertahankan untuk analisis penjualan umum |
| Baris duplikat | Diperiksa sebelum dikeluarkan dari data bersih |
| InvoiceNo diawali C | Ditandai sebagai transaksi pembatalan |
| Quantity negatif | Ditandai untuk pemeriksaan retur atau pembatalan |
| UnitPrice negatif | Ditandai untuk pemeriksaan lebih lanjut |
| Tipe data tidak sesuai | Dimasukkan ke proses pemeriksaan atau quarantine |

## 6. Aturan Transformasi

- CustomerID akan disimpan sebagai string.
- InvoiceDate akan menggunakan tipe datetime.
- Quantity akan menggunakan tipe integer.
- UnitPrice akan menggunakan tipe numerik desimal.
- Revenue atau nilai penjualan per baris akan dihitung menggunakan rumus:

Revenue = Quantity × UnitPrice

Perlakuan terhadap pembatalan dan retur akan ditentukan secara eksplisit sebelum perhitungan analisis penjualan.

## 7. Catatan

Data contract ini menjadi pedoman awal dalam proses pengolahan data. Aturan dapat diperbarui berdasarkan hasil validasi dan temuan selama implementasi pipeline, dengan tetap mendokumentasikan setiap perubahan.