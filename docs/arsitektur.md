# Perancangan Arsitektur Data Processing Workflow

## 1. Gambaran Umum

Proyek ini dirancang untuk membangun sistem pengolahan data secara end-to-end menggunakan dataset Online Retail dari UCI Machine Learning Repository.

Sistem akan memproses data mulai dari pengambilan data mentah, validasi, pembersihan, transformasi, pemodelan, penyimpanan analitis, hingga menghasilkan informasi yang dapat digunakan untuk analisis penjualan dan segmentasi pelanggan.

## 2. Komponen Arsitektur

1. **Public Dataset:** Dataset Online Retail dalam format Excel sebagai sumber data.
2. **Data Ingestion:** Proses mengambil dan menyimpan data mentah.
3. **Data Validation:** Memeriksa kualitas data berdasarkan aturan yang telah ditentukan.
4. **Data Cleaning and Transformation:** Membersihkan dan mengubah data agar siap dianalisis.
5. **Data Modeling:** Membentuk struktur Star Schema.
6. **Analytical Storage:** Menyimpan data hasil pengolahan menggunakan DuckDB.
7. **Data Analysis:** Menghasilkan analisis tren penjualan dan segmentasi pelanggan.
8. **Orchestration:** Mengatur urutan eksekusi proses menggunakan DAG.
9. **Monitoring and Testing:** Memantau proses serta menguji kualitas dan keberhasilan pipeline.
10. **Deployment and CI/CD:** Mendukung proses eksekusi yang konsisten menggunakan Docker dan GitHub Actions.

## 3. Alur Pengolahan Data

Data berasal dari UCI Online Retail. Data tersebut akan melalui proses ingestion, validation, cleaning, transformation, dan modeling sebelum disimpan dalam analytical storage.

Selanjutnya, data digunakan untuk menghasilkan analisis penjualan dan segmentasi pelanggan.

Seluruh proses akan diatur menggunakan DAG orchestration, dilengkapi automated testing, monitoring, serta mekanisme deployment.

## 4. Teknologi yang Direncanakan

- Bahasa pemrograman: Python
- Pengolahan data: Pandas
- Analytical storage: DuckDB
- Orchestration: Airflow atau alternatif DAG yang sesuai
- Version control: Git dan GitHub
- CI/CD: GitHub Actions
- Deployment: Docker
- Visualisasi: Matplotlib
