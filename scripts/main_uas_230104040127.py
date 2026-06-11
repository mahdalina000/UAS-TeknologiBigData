import findspark
findspark.init()

import os
import time
import random
from datetime import datetime, timedelta
from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql.types import StructType, StructField, StringType, DoubleType, TimestampType

# 1. Inisialisasi Spark Session
spark = SparkSession.builder \
    .appName("UAS_BigData_230104040127") \
    .config("spark.sql.warehouse.dir", "/tmp/spark-warehouse") \
    .getOrCreate()

# Definisi Absolute Path sesuai ketentuan UAS
BASE_PATH = "/home/mahdalina/bigdata-project/uas-tbg-230104040127/output"
os.makedirs(BASE_PATH, exist_ok=True)

# Schema data IoT
schema = StructType([
    StructField("timestamp", TimestampType(), True),
    StructField("sector", StringType(), True),
    StructField("power_usage", DoubleType(), True)
])

print("🚀 Engine Smart Energy Ingestion Dimulai (Simulasi 150 Menit)...")

# Koreksi simulasi data berjalan mundur agar dataset langsung terisi penuh untuk dashboard
base_time = datetime.now() - timedelta(minutes=150)
sectors = ["Industrial_A", "Industrial_B", "Residential_C"]
all_data = []

# Generate data per menit selama 150 menit
for i in range(150):
    current_time = base_time + timedelta(minutes=i)
    for sector in sectors:
        # Konsumsi energi acak antara 100 - 1000 kWh sesuai soal
        power = float(random.randint(100, 1000))
        all_data.append((current_time, sector, power))

# Buat DataFrame awal
df = spark.createDataFrame(all_data, schema=schema)

# 2. Spark Processing & Aggregations
# Perhitungan 1: Total konsumsi energi per sektor
df_total = df.groupBy("sector").agg(F.sum("power_usage").alias("total_power"))

# Perhitungan 2: Agregasi konsumsi tiap 10 menit
df_time = df.groupBy(
    F.window("timestamp", "10 minutes"), "sector"
).agg(F.sum("power_usage").alias("power_per_time")).select(
    F.col("window.start").alias("timestamp"), "sector", "power_per_time"
)

# Perhitungan 3: Dataset AI berdasarkan hour (jam)
df_ml = df.withColumn("hour", F.hour("timestamp")) \
          .groupBy("hour", "sector") \
          .agg(F.avg("power_usage").alias("power_usage"))

# 3. Simpan ke format Parquet menggunakan Overwrite & Absolute Path
print("💾 Menyimpan data hasil agregasi ke Parquet Warehouse...")
df_total.write.mode("overwrite").parquet(f"{BASE_PATH}/energy_total")
df_time.write.mode("overwrite").parquet(f"{BASE_PATH}/energy_time")
df_ml.write.mode("overwrite").parquet(f"{BASE_PATH}/ml_energy")

print("✅ Semua file Parquet berhasil dibuat! Engine sukses berjalan.")
spark.stop()