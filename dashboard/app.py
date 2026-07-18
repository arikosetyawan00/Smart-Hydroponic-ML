import streamlit as st
import pandas as pd
import joblib
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
from streamlit_autorefresh import st_autorefresh
from pathlib import Path
# ==========================================
# Page Configuration
# ==========================================

st.set_page_config(
    page_title="Smart Hydroponic Forecasting Dashboard",
    page_icon="🌿",
    layout="wide"
)

# ==========================================
# Auto Refresh Dashboard
# ==========================================

st_autorefresh(
    interval=1000,      # 1000 ms = 1 detik
    limit=None,
    key="dashboard_refresh"
)
# ==========================================
# Dataset Path
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "Final" / "hydroponic_dataset_final.csv"

# ==========================================
# Model Path
# ==========================================

MODEL_DIR = BASE_DIR / "models"

TDS_MODEL_PATH = MODEL_DIR / "lr_tds.pkl"
PH_MODEL_PATH = MODEL_DIR / "lr_ph.pkl"
WATER_MODEL_PATH = MODEL_DIR / "lr_water.pkl"

# ==========================================
# Load Dataset
# ==========================================

df = pd.read_csv(DATA_PATH)

# ==========================================
# Load ML Models
# ==========================================

lr_tds = joblib.load(TDS_MODEL_PATH)
lr_ph = joblib.load(PH_MODEL_PATH)
lr_water = joblib.load(WATER_MODEL_PATH)
# ==========================================
# Current Sensor Data
# ==========================================

latest = df.iloc[-1]
# ==========================================
# Prepare Input for Forecast
# ==========================================

feature_columns = [
    "temperature",
    "humidity",
    "distance",
    "tds",
    "ph"
]

window = 60

last_window = (
    df[feature_columns]
    .tail(window)
    .values
)

X_input = last_window.reshape(1, -1)

# ==========================================
# Forecast Function
# ==========================================

def forecast_sensor():

    forecast_tds = lr_tds.predict(X_input)[0]

    forecast_ph = lr_ph.predict(X_input)[0]

    forecast_water = lr_water.predict(X_input)[0]

    return forecast_tds, forecast_ph, forecast_water
forecast_tds, forecast_ph, forecast_water = forecast_sensor()


# ==========================================
# AI Recommendation
# ==========================================

recommendations = []

# ---------- TDS ----------
if forecast_tds < 500:
    recommendations.append("🌱 Tambahkan Nutrisi")

elif forecast_tds > 1200:
    recommendations.append("⚠️ TDS Terlalu Tinggi")

# ---------- pH ----------
if forecast_ph < 5.5:
    recommendations.append("🧪 Tambahkan pH Up")

elif forecast_ph > 7.0:
    recommendations.append("🧪 Tambahkan pH Down")

# ---------- Water ----------
if forecast_water > 18:
    recommendations.append("💧 Tambahkan Air")

# ---------- Semua Normal ----------
if len(recommendations) == 0:
    recommendations.append("✅ Semua Kondisi Optimal")

# ==========================================
# Data for Visualization
# ==========================================

chart_df = df.tail(60).copy()

chart_df.reset_index(drop=True, inplace=True)

chart_df["Time"] = chart_df.index
# ==========================================
# Sensor Status Function
# ==========================================

def sensor_status(sensor, value):


    if sensor == "temperature":

        if value < 20:
            return "🔵 Cold"

        elif value <= 30:
            return "🟢 Normal"

        elif value <= 35:
            return "🟡 Warning"

        else:
            return "🔴 Critical"

    elif sensor == "humidity":

        if value < 60:
            return "🟡 Low"

        elif value <= 85:
            return "🟢 Normal"

        else:
            return "🔴 High"

    elif sensor == "tds":

        if value < 500:
            return "🟡 Low"

        elif value <= 1200:
            return "🟢 Normal"

        else:
            return "🔴 High"

    elif sensor == "ph":

        if value < 5.5:
            return "🟡 Acid"

        elif value <= 7.0:
            return "🟢 Optimal"

        else:
            return "🔴 Alkali"

    elif sensor == "distance":

        if value > 18:
            return "🟡 Low Water"

        else:
            return "🟢 Good"

    return "-"
# ==========================================
# Current Sensor Status
# ==========================================

temperature_status = sensor_status(
    "temperature",
    latest["temperature"]
)

humidity_status = sensor_status(
    "humidity",
    latest["humidity"]
)

tds_status = sensor_status(
    "tds",
    latest["tds"]
)

ph_status = sensor_status(
    "ph",
    latest["ph"]
)

water_status = sensor_status(
    "distance",
    latest["distance"]
)
# ==========================================
# Gauge Chart Function
# ==========================================

def create_gauge(title, value, min_value, max_value):

    fig = go.Figure(go.Indicator(

        mode="gauge+number",

        value=value,

        title={"text": title},

        gauge={

            "axis": {
                "range": [min_value, max_value]
            },

            "bar": {
                "color": "green"
            },

            "steps": [

                {
                    "range": [min_value, (max_value-min_value)*0.5],
                    "color": "#90EE90"
                },

                {
                    "range": [(max_value-min_value)*0.5, max_value],
                    "color": "#FFD580"
                }

            ]

        }

    ))

    fig.update_layout(
        height=250,
        margin=dict(l=20, r=20, t=50, b=20)
    )

    return fig
# ==========================================
# Header
# ==========================================

st.title("🌿 Smart Hydroponic Forecasting Dashboard")
st.success("🟢 Dashboard Active (Auto Refresh setiap 1 detik)")
st.caption(
    f"Last Update : {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}"
)
st.markdown("""
### AI-Based Hydroponic Monitoring and Forecasting System
""")

st.divider()
# ==========================================
# Sidebar
# ==========================================

st.sidebar.title("🌿 Smart Hydroponic")

st.sidebar.success("🟢 System Online")

st.sidebar.markdown("---")

st.sidebar.subheader("Sensor Status")

st.sidebar.write(f"🌡 Temperature : {temperature_status}")

st.sidebar.write(f"💧 Humidity : {humidity_status}")

st.sidebar.write(f"🧪 TDS : {tds_status}")

st.sidebar.write(f"⚗ pH : {ph_status}")

st.sidebar.write(f"🚰 Water Level : {water_status}")
# ==========================================
# Layout
# ==========================================

left_col, right_col = st.columns(2)

# ==========================================
# Current Sensor
# ==========================================

# ==========================================
# Current Sensor
# ==========================================

with left_col:

    st.subheader("📡 Current Sensor")

    metric1, metric2 = st.columns(2)

    with metric1:

        st.metric(
            "🌡 Temperature",
            f"{latest['temperature']:.2f} °C"
        )

        st.metric(
            "🧪 TDS",
            f"{latest['tds']:.1f} ppm"
        )

        st.metric(
            "🚰 Water Level",
            f"{latest['distance']:.1f} cm"
        )

    with metric2:

        st.metric(
            "💧 Humidity",
            f"{latest['humidity']:.1f} %"
        )

        st.metric(
            "⚗ pH",
            f"{latest['ph']:.2f}"
        )

# ==========================================
# Forecast
# ==========================================

with right_col:

    st.subheader("🔮 Forecast (2 Minutes Ahead)")

    metric3, metric4 = st.columns(2)

    with metric3:

        # Belum diprediksi (sementara gunakan nilai saat ini)
        st.metric(
            "🌡 Temperature",
            f"{latest['temperature']:.2f} °C"
        )

        st.metric(
            "🧪 TDS",
            f"{forecast_tds:.1f} ppm"
        )

        st.metric(
            "🚰 Water Level",
            f"{forecast_water:.1f} cm"
        )

    with metric4:

        # Belum diprediksi (sementara gunakan nilai saat ini)
        st.metric(
            "💧 Humidity",
            f"{latest['humidity']:.1f} %"
        )

        st.metric(
            "⚗ pH",
            f"{forecast_ph:.2f}"
        )

st.divider()

# ==========================================
# Recommendation
# ==========================================

st.subheader("🤖 AI Recommendation")

if recommendations:

    for rec in recommendations:
        st.success(rec)

else:

    st.info("Belum ada rekomendasi.")

st.divider()

st.divider()

st.subheader("📊 Sensor Gauge")

g1, g2, g3 = st.columns(3)

with g1:

    fig = create_gauge(
        "TDS",
        latest["tds"],
        0,
        1500
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with g2:

    fig = create_gauge(
        "pH",
        latest["ph"],
        0,
        14
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with g3:

    fig = create_gauge(
        "Water Level",
        latest["distance"],
        0,
        30
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
st.divider()

st.subheader("📊 Dataset Summary")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        "Total Records",
        len(df)
    )

with c2:
    st.metric(
        "Average TDS",
        f"{df['tds'].mean():.1f} ppm"
    )

with c3:
    st.metric(
        "Average pH",
        f"{df['ph'].mean():.2f}"
    )

with c4:
    st.metric(
        "Average Temperature",
        f"{df['temperature'].mean():.1f} °C"
    )
st.divider()

st.subheader("📥 Download Dataset")

csv = df.to_csv(index=False)

st.download_button(
    label="⬇ Download CSV",
    data=csv,
    file_name="hydroponic_dataset.csv",
    mime="text/csv"
)

st.divider()

st.subheader("🧠 Machine Learning Information")

model_info = pd.DataFrame({

    "Target":[
        "TDS",
        "pH",
        "Water Level"
    ],

    "Model":[
        "Linear Regression",
        "Linear Regression",
        "Linear Regression"
    ],

    "Forecast Horizon":[
        "120 Seconds",
        "120 Seconds",
        "120 Seconds"
    ]

})

st.dataframe(
    model_info,
    use_container_width=True
)

# ==========================================
# Chart
# ==========================================

st.subheader("📈 Sensor Trend")

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🌡 Temperature",
    "💧 Humidity",
    "🧪 TDS",
    "⚗ pH",
    "🚰 Water Level"
])
with tab1:

    fig = px.line(
        chart_df,
        x="Time",
        y="temperature",
        title="Temperature Trend"
    )

    st.plotly_chart(fig, use_container_width=True)
    
with tab2:

    fig = px.line(
        chart_df,
        x="Time",
        y="humidity",
        title="Humidity Trend"
    )

    st.plotly_chart(fig, use_container_width=True)

with tab3:

    fig = px.line(
        chart_df,
        x="Time",
        y="tds",
        title="TDS Trend"
    )

    st.plotly_chart(fig, use_container_width=True)

with tab4:

    fig = px.line(
        chart_df,
        x="Time",
        y="ph",
        title="pH Trend"
    )

    st.plotly_chart(fig, use_container_width=True)

with tab5:

    fig = px.line(
        chart_df,
        x="Time",
        y="distance",
        title="Water Level Trend"
    )

    st.plotly_chart(fig, use_container_width=True)


st.divider()

st.markdown(
"""
---
### 🌿 Smart Hydroponic Forecasting Dashboard

Developed by **Ariko Yahya Setyawan**

Machine Learning • IoT • Streamlit Dashboard

© 2026
"""
)