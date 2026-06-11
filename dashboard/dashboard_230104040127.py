import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os
from sklearn.linear_model import LinearRegression

# 1. Konfigurasi Halaman & Tema Profesional
st.set_page_config(
    page_title="Smart Energy IoT Analytics", 
    page_icon="⚡", 
    layout="wide"
)

# Custom CSS untuk tampilan modern ala Enterprise Dashboard
# PERBAIKAN: Mengganti 'unsafe_scale=True' menjadi 'unsafe_allow_html=True' sesuai image_47cfcc.png
st.markdown("""
    <style>
    .main { background-color: #f8f9fa; }
    .kpi-box {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        border-left: 5px solid #007bff;
        margin-bottom: 15px;
    }
    .ai-box {
        background-color: #eef9ff;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #17a2b8;
    }
    </style>
""", unsafe_allow_html=True)

# Path data Parquet sesuai instruksi berkas UAS_TBG_20252_TI23B.pdf
BASE_PATH = "/home/mahdalina/bigdata-project/uas-tbg-230104040127/output"

# Header Utama Dashboard
st.markdown("<h1 style='text-align: center; color: #1e293b;'>⚡ Smart Energy Consumption Analytics</h1>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align: center; color: #64748b; font-weight: normal;'>Big Data Pipeline: Energy Sensor → Spark ETL → Parquet → AI Forecasting</h4>", unsafe_allow_html=True)

# Validasi Ketersediaan Data Parquet
if not os.path.exists(f"{BASE_PATH}/energy_total") or not os.path.exists(f"{BASE_PATH}/energy_time"):
    st.error("⚠️ Data Parquet tidak ditemukan! Pastikan script engine Spark telah dijalankan.")
else:
    # Membaca data Parquet ke Pandas
    df_total = pd.read_parquet(f"{BASE_PATH}/energy_total")
    df_time = pd.read_parquet(f"{BASE_PATH}/energy_time").sort_values("timestamp")
    df_ml = pd.read_parquet(f"{BASE_PATH}/ml_energy")

    # Sidebar Filter yang Dipercantik
    st.sidebar.markdown("### 🛠️ **Panel Kontrol**")
    list_sektor = df_time['sector'].unique()
    selected_sector = st.sidebar.selectbox("🎯 Pilih Sektor Analisis:", list_sektor)
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("**UAS Semester Genap**")

    # Filter Dataset berdasarkan Sektor Terpilih
    filtered_total = df_total[df_total['sector'] == selected_sector]
    filtered_time = df_time[df_time['sector'] == selected_sector]
    filtered_ml = df_ml[df_ml['sector'] == selected_sector]

    # Layout Utama: 2 Kolom (Kiri: KPI & Analisis, Kanan: Grafik Tren)
    col1, col2 = st.columns([1, 2])

    with col1:
        st.markdown("### 📊 **Ringkasan Data**")
        total_kwh = filtered_total['total_power'].values[0] if not filtered_total.empty else 0
        
        # Kotak KPI Total Konsumsi yang Lebih Atraktif
        st.markdown(f"""
            <div class='kpi-box'>
                <p style='color: #6c757d; font-size: 14px; margin: 0;'>TOTAL KONSUMSI ENERGI</p>
                <h2 style='color: #2b3a4a; margin: 5px 0;'>{total_kwh:,.2f} <span style='font-size: 18px;'>kWh</span></h2>
                <p style='color: #28a745; font-size: 12px; margin: 0;'>🟢 Sektor Terpantau: <b>{selected_sector}</b></p>
            </div>
        """, unsafe_allow_html=True)

        # Analisis Output Wajib: Jam Beban Tertinggi
        if not filtered_ml.empty:
            peak_row = filtered_ml.loc[filtered_ml['power_usage'].idxmax()]
            st.warning(f"⚠️ **Analisis Jam Tertinggi:**\nBeban puncak tertinggi di sektor **{selected_sector}** terdeteksi pada pukul **{int(peak_row['hour'])}:00** dengan rata-rata konsumsi mencapai **{peak_row['power_usage']:.2f} kWh**.")

    with col2:
        st.markdown(f"### 📈 **Tren Konsumsi Listrik ({selected_sector})**")
        
        # Grafik Plotly Line Dipercantik dengan Tema Warna Modern & Grid Transparan
        fig = px.line(
            filtered_time, 
            x='timestamp', 
            y='power_per_time',
            labels={'power_per_time': 'Konsumsi Daya (kWh)', 'timestamp': 'Waktu (Per 10 Menit)'},
            template="plotly_white"
        )
        fig.update_traces(line=dict(color="#007bff", width=3), marker=dict(size=6, color="#ffc107"))
        fig.update_layout(
            margin=dict(l=20, r=20, t=10, b=20),
            height=300,
            hovermode="x unified"
        )
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    
    # Bagian Khusus Machine Learning AI Forecasting
    st.markdown("### 🤖 **AI Forecasting Engine (Linear Regression)**")
    
    if not filtered_ml.empty and len(filtered_ml) > 1:
        X = filtered_ml[['hour']].values
        y = filtered_ml['power_usage'].values

        # Training Model Scikit-Learn
        model = LinearRegression()
        model.fit(X, y)

        # Layout Interaktif ML
        ml_col1, ml_col2 = st.columns([1, 2])
        
        with ml_col1:
            input_jam = st.slider("🕰️ Atur Jam untuk Prediksi Beban (0 - 23):", 0, 23, 14)
            pred_value = max(0.0, float(model.predict([[input_jam]])[0]))
            
            # Status Alerts berdasarkan hasil prediksi AI
            if pred_value > 700:
                status_html = "<span style='color: #dc3545; font-weight: bold;'>🚨 CRITICAL (LONJAKAN TINGGI)</span>"
            elif pred_value > 400:
                status_html = "<span style='color: #ffc107; font-weight: bold;'>⚠️ WARNING (BEBAN MENENGAH)</span>"
            else:
                status_html = "<span style='color: #28a745; font-weight: bold;'>🟢 NORMAL (AMAN)</span>"
                
            st.markdown(f"""
                <div class='ai-box'>
                    <p style='margin: 0; color: #495057;'>Hasil Prediksi AI Jam {input_jam}:00 :</p>
                    <h3 style='color: #117a8b; margin: 5px 0;'>{pred_value:.2f} kWh</h3>
                    <p style='margin: 0; font-size: 13px;'>Status Sistem: {status_html}</p>
                </div>
            """, unsafe_allow_html=True)
            
        with ml_col2:
            # Grafik Komparasi AI: Garis Tren Model vs Data Aktual
            hours_range = pd.DataFrame({'hour': range(24)})
            hours_range['pred_usage'] = model.predict(hours_range[['hour']].values)
            hours_range['pred_usage'] = hours_range['pred_usage'].clip(lower=0)
            
            fig_ml = go.Figure()
            # Data Aktual
            fig_ml.add_trace(go.Scatter(x=filtered_ml['hour'], y=filtered_ml['power_usage'], mode='markers', name='Data Sensor', marker=dict(color='#6c757d', size=8)))
            # Garis Prediksi AI
            fig_ml.add_trace(go.Scatter(x=hours_range['hour'], y=hours_range['pred_usage'], mode='lines', name='Garis Regresi AI', line=dict(color='#17a2b8', width=2, dash='dash')))
            
            fig_ml.update_layout(
                title=dict(text="Model Linear Regression: Jam vs Konsumsi Energi", font=dict(size=14)),
                xaxis_title="Jam (0-23)",
                yaxis_title="Rata-rata Konsumsi (kWh)",
                template="plotly_white",
                height=250,
                margin=dict(l=20, r=20, t=30, b=20)
            )
            st.plotly_chart(fig_ml, use_container_width=True)