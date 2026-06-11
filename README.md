# ⚡ Smart Energy Consumption Analytics - Big Data Pipeline
> **Ujian Akhir Semester (UAS) - Semester Genap 20252** > **Mata Kuliah:** Teknologi Big Data | **Dosen Pengampu:** Muhayat, M.IT  
> **Hari / Tanggal:** Kamis, 11 Juni 2026  

---

## 👤 Identitas Mahasiswa
* **Nama :** Mahdalina
* **NIM :** 230104040127
* **Kelas :** TI23B (NIM Akhir Ganjil)
* **Program Studi :** Teknologi Informasi

---

## 📌 Deskripsi Proyek
Proyek ini merupakan implementasi **Big Data Pipeline** ujung-ke-ujung (End-to-End) untuk melakukan monitoring dan prediksi konsumsi energi pada kawasan industri menggunakan data sensor digital berbasis IoT. Sistem dirancang untuk menangani beban simulasi data selama 150 menit secara simultan guna memprediksi lonjakan konsumsi listrik di masa mendatang menggunakan kecerdasan buatan.

### Arsitektur Pipeline:
```text
Energy Sensor (IoT) ──> Spark ETL Engine ──> Parquet Warehouse ──> AI Forecasting ──> Streamlit Dashboard
🛠️ Spesifikasi Teknologi & Framework
Sistem Operasi / Environtment: Linux Server / WSL

Bahasa Pemrograman: Python 3

Framework Big Data: Apache Spark (PySpark)

Format Penyimpanan: Parquet (Data Warehouse)

Machine Learning Engine: Scikit-Learn (Linear Regression)

Visualisasi & UI: Streamlit & Plotly Express

📂 Struktur Direktori Proyek
Plaintext
uas-tbg-230104040127/
├── dashboard/
│   └── dashboard_230104040127.py    # UI Dashboard Premium & Visualisasi ML AI
├── scripts/
│   └── main_uas_230104040127.py     # Spark Ingestion, Aggregation, & Parquet Writer
├── output/                          # Storage Parquet (Data Warehouse Terkompresi)
│   ├── energy_total/
│   ├── energy_time/
│   └── ml_energy/
├── venv/                            # Python Virtual Environment
├── .gitignore                       # Ignored files (venv/ & output/)
└── README.md                        # Dokumentasi Proyek (File Ini)
🚀 Panduan Menjalankan Aplikasi
1. Kloning Repositori & Masuk Folder
Bash
git clone [https://github.com/mahdalina000/UAS-TeknologiBigData.git](https://github.com/mahdalina000/UAS-TeknologiBigData.git)
cd UAS-TeknologiBigData
2. Aktivasi Virtual Environment & Install Dependensi
Bash
source venv/bin/activate
pip install findspark pyspark streamlit plotly pandas scikit-learn
3. Eksekusi Spark ETL Engine (Terminal 1)
Menjalankan pemrosesan data sensor, agregasi waktu nyata, dan penulisan database Parquet:

Bash
python3 scripts/main_uas_230104040127.py
4. Jalankan Streamlit Dashboard (Terminal 2)
Membuka antarmuka interaktif pemantauan energi dan simulasi forecasting bertenaga AI:

Bash
streamlit run dashboard/dashboard_230104040127.py
📊 Fitur Utama Dashboard
Penyaringan Spasial Dinamis: Sidebar interaktif untuk memfilter area amatan sensor (Industrial_A, Industrial_B, Residential_C).

Key Performance Indicator (KPI): Menampilkan metrik akumulasi total konsumsi energi dalam satuan kWh.

Analisis Kepadatan Waktu Beban Puncak: Otomasi algoritma Spark dalam mendeteksi dan menampilkan jam beban tertinggi secara instan.

AI Forecasting Line: Representasi visual garis regresi linier yang memproyeksikan kecenderungan konsumsi daya berdasarkan jam operasional.

Early Warning System: Status otomatis dinamis (NORMAL, WARNING, CRITICAL) berdasarkan hasil komputasi prediksi beban listrik demi mencegah blackout atau kelebihan muatan jaringan (overload).


---
