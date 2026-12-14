# Hasil Exploratory Data Analysis (EDA)

## 1. Informasi Dataset

Dataset yang digunakan dalam proyek ini adalah Online Retail yang diperoleh dari UCI Machine Learning Repository.

- Nama dataset: Online Retail
- Sumber: UCI Machine Learning Repository
- Format: Excel (.xlsx)
- Jumlah baris: 541.909
- Jumlah kolom: 8
- Jumlah negara: 38
- Periode transaksi: 1 Desember 2010 – 9 Desember 2011

Sumber dataset: https://archive.ics.uci.edu/dataset/352/online+retail

## 2. Struktur Dataset

Dataset memiliki delapan kolom sebagai berikut:

| Kolom | Keterangan |
|---|---|
| InvoiceNo | Nomor faktur transaksi |
| StockCode | Kode produk |
| Description | Deskripsi produk |
| Quantity | Jumlah barang |
| InvoiceDate | Tanggal dan waktu transaksi |
| UnitPrice | Harga satuan barang |
| CustomerID | Identitas pelanggan |
| Country | Negara pelanggan |

## 3. Hasil Pemeriksaan Awal Data

Berdasarkan pemeriksaan menggunakan Python, diperoleh hasil berikut:

| Pemeriksaan | Hasil |
|---|---:|
| Total baris data | 541.909 |
| Total kolom | 8 |
| Description kosong | 1.454 |
| CustomerID kosong | 135.080 |
| Data duplikat | 5.268 |
| Transaksi dengan InvoiceNo diawali C | 9.288 |
| Jumlah negara | 38 |
| Quantity minimum | -80.995 |
| Quantity maksimum | 80.995 |
| UnitPrice minimum | -11.062,06 |
| UnitPrice maksimum | 38.970 |

Hasil pemeriksaan menunjukkan bahwa dataset memiliki nilai kosong, data duplikat, transaksi pembatalan, dan nilai negatif yang perlu diperiksa lebih lanjut.

## 4. Visualisasi dan Analisis EDA

### 4.1 Jumlah Invoice per Bulan

![Grafik Jumlah Invoice per Bulan](../data/sample/eda_bulanan.png)

Berdasarkan hasil visualisasi jumlah invoice per bulan, terlihat bahwa aktivitas transaksi mengalami fluktuasi selama periode Desember 2010 hingga Desember 2011.

Jumlah invoice mencapai puncak pada November 2011 dengan jumlah sekitar 3.500 invoice. Sementara itu, jumlah invoice pada Desember 2011 mengalami penurunan. Penurunan tersebut tidak dapat langsung diartikan sebagai penurunan aktivitas penjualan karena data hanya tersedia sampai tanggal 9 Desember 2011.

### 4.2 Top 10 Negara Berdasarkan Jumlah Baris Transaksi

![Grafik Top 10 Negara](../data/sample/eda_negara.png)

Berdasarkan hasil visualisasi, United Kingdom merupakan negara dengan jumlah baris transaksi paling dominan, yaitu hampir mencapai 500.000 baris. Germany menempati posisi kedua, diikuti oleh France dan EIRE.

Hasil ini menunjukkan bahwa dataset Online Retail sangat didominasi oleh aktivitas transaksi dari United Kingdom. Perlu diperhatikan bahwa grafik ini menunjukkan jumlah baris transaksi, bukan jumlah invoice unik atau total pendapatan.

### 4.3 Distribusi Quantity

![Grafik Distribusi Quantity](../data/sample/eda_quantity.png)

Berdasarkan visualisasi distribusi Quantity, sebagian besar data terkonsentrasi pada rentang nilai yang mendekati nol. Dataset juga memiliki nilai Quantity negatif dan positif dengan rentang yang cukup besar, yaitu dari -80.995 hingga 80.995.

Nilai Quantity negatif perlu diperiksa lebih lanjut karena dapat berkaitan dengan retur atau pembatalan transaksi. Rentang nilai yang lebar juga menunjukkan adanya nilai ekstrem yang perlu dianalisis sebelum proses transformasi data.

## 5. Kesimpulan EDA

Berdasarkan hasil Exploratory Data Analysis terhadap dataset Online Retail, diketahui bahwa dataset memiliki 541.909 baris data dan 8 kolom yang mencakup informasi transaksi, produk, pelanggan, tanggal transaksi, harga, dan negara.

Hasil pemeriksaan awal menunjukkan adanya 1.454 nilai kosong pada kolom Description dan 135.080 nilai kosong pada kolom CustomerID. Selain itu, ditemukan 5.268 baris duplikat dan 9.288 baris dengan InvoiceNo yang diawali huruf C.

Hasil visualisasi menunjukkan bahwa aktivitas transaksi didominasi oleh United Kingdom. Jumlah invoice bulanan mengalami fluktuasi dan mencapai puncak pada November 2011. Distribusi Quantity juga memperlihatkan adanya nilai negatif dan nilai ekstrem yang perlu diperiksa lebih lanjut.

Berdasarkan temuan tersebut, dataset memerlukan proses validasi, pemeriksaan duplikasi, penanganan data tidak lengkap, serta pemeriksaan transaksi pembatalan dan nilai ekstrem sebelum digunakan untuk analisis lebih lanjut.

## 6. Rencana Penanganan Data

Berdasarkan hasil EDA, beberapa kondisi data yang perlu ditangani pada tahap berikutnya adalah:

1. Memeriksa dan menangani nilai kosong pada kolom Description.
2. Mempertahankan CustomerID kosong untuk kebutuhan analisis penjualan umum, tetapi mengecualikannya dari analisis pelanggan yang memerlukan identitas pelanggan.
3. Memeriksa data duplikat sebelum menentukan penanganannya.
4. Memisahkan transaksi pembatalan untuk dianalisis secara terpisah.
5. Memeriksa Quantity dan UnitPrice negatif sebelum menentukan aturan validasi dan transformasi.

