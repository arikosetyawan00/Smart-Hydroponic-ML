<div align="center">

# 🌿 Smart Hydroponic Forecasting Dashboard

### AI-Based Hydroponic Monitoring and Forecasting System

An end-to-end Machine Learning project that combines **IoT sensor monitoring**, **time-series forecasting**, and an **interactive Streamlit dashboard** to support smarter hydroponic management.

<img src="assets/Dashboard 1.jpeg" width="900"/>

</div>

---

# 📖 Project Overview

Hydroponic farming requires continuous monitoring of environmental conditions to ensure optimal plant growth. Manual monitoring is inefficient and can lead to delayed responses when environmental conditions change.

This project develops an intelligent hydroponic monitoring system capable of:

- 📡 Monitoring environmental sensor values
- 🔮 Forecasting hydroponic conditions **2 minutes ahead**
- 🤖 Providing AI-based recommendations
- 📊 Visualizing historical sensor trends
- 🌐 Displaying all information in an interactive dashboard

The project integrates **IoT**, **Machine Learning**, and **Data Visualization** into a single application.

---

# 🎯 Objectives

- Build an end-to-end Machine Learning forecasting pipeline.
- Predict future hydroponic conditions.
- Assist users in monitoring sensor conditions.
- Provide automatic recommendations based on predicted values.
- Deploy the forecasting model into an interactive dashboard.

---

# 🌱 Monitored Parameters

| Sensor | Description |
|---------|-------------|
| 🌡 Temperature | Air Temperature (°C) |
| 💧 Humidity | Relative Humidity (%) |
| 🚰 Distance | Water Level Sensor (cm) |
| 🧪 TDS | Total Dissolved Solids (ppm) |
| ⚗ pH | Water Acidity |

---

# 📂 Dataset

The dataset was collected from an IoT-based hydroponic monitoring system.

Data collection was performed in **multiple recording sessions**, where each session generated a separate CSV file. These files were cleaned, merged, and transformed into a unified dataset for Machine Learning.

## Dataset Features

| Feature |
|---------|
| temperature |
| humidity |
| distance |
| tds |
| ph |

## Prediction Targets

- tds_target
- ph_target
- water_target

---

# 🔍 Exploratory Data Analysis (EDA)

Data preprocessing included:

- Handling duplicated records
- Feature selection
- Time-series preparation
- Sliding Window generation
- Forecast target generation

Time-series configuration:

| Parameter | Value |
|-----------|------:|
| Window Size | 60 observations |
| Forecast Horizon | 120 seconds |
| Features | 5 |
| Targets | 3 |

---

# 🤖 Machine Learning Models

Four regression algorithms were evaluated.

| Model | Status |
|--------|--------|
| Linear Regression | ✅ Selected |
| Random Forest | Evaluated |
| Extra Trees | Evaluated |
| XGBoost | Evaluated |

---

# 📊 Model Performance

## Forecast TDS

| Model | MAE | RMSE | R² |
|--------|------:|------:|------:|
| Linear Regression | **30.20** | **50.07** | **0.731** |
| Random Forest | 350.35 | 371.85 | -13.82 |
| Extra Trees | 332.64 | 348.92 | -12.05 |
| XGBoost | 371.69 | 388.18 | -15.15 |

---

## Forecast pH

| Model | MAE | RMSE | R² |
|--------|------:|------:|------:|
| Linear Regression | **2.14** | **2.68** | **0.028** |
| Random Forest | 2.79 | 3.08 | -0.28 |
| Extra Trees | 3.08 | 3.33 | -0.50 |
| XGBoost | 2.24 | 2.92 | -0.15 |

---

## Forecast Water Level

| Model | MAE | RMSE | R² |
|--------|------:|------:|------:|
| Linear Regression | **2.35** | **6.84** | **0.681** |
| Random Forest | 12.49 | 17.21 | -1.02 |
| Extra Trees | 8.60 | 12.44 | -0.06 |
| XGBoost | 11.12 | 15.77 | -0.70 |

---

# 🏆 Selected Model

Based on the evaluation results, **Linear Regression** achieved the best overall performance and was selected for deployment.

Reasons:

- Highest R²
- Lowest MAE
- Lowest RMSE
- Stable prediction performance
- Lightweight model suitable for deployment

---

# 🖥 Dashboard Features

The dashboard provides:

- 📡 Current Sensor Monitoring
- 🔮 Forecast (2 Minutes Ahead)
- 🤖 AI Recommendation
- 📊 Gauge Visualization
- 📈 Interactive Sensor Trends
- 📥 Dataset Download
- 📊 Dataset Summary
- 🔄 Auto Refresh

---

# 📷 Dashboard Preview

## Home

<img src="assets/Dashboard 1.jpeg"/>

---

## Current Sensor

<img src="assets/Dashboard 2.jpeg"/>

---

## Forecast

<img src="assets/Dashboard 3.jpeg"/>

---

## Recommendation

<img src="assets/Dashboard 4.jpeg"/>

---

## Gauge Visualization

<img src="assets/Dashboard 5.jpeg"/>

---

## Trend Visualization

<img src="assets/Dashboard 6.jpeg"/>

---

## Dataset Summary

<img src="assets/Dashboard 7.jpeg"/>

---

# 🏗 Project Structure

```text
SMART-HYDROPONIC-ML

├── api/
├── assets/
├── dashboard/
│   └── app.py
├── data/
│   ├── raw/
│   └── Final/
├── models/
├── notebooks/
├── src/
├── tests/
├── README.md
└── requirements.txt
```
# 🔄 Project Workflow

```text
Data Collection
      │
      ▼
Exploratory Data Analysis (EDA)
      │
      ▼
Data Preprocessing
      │
      ▼
Feature Engineering
      │
      ▼
Model Training
      │
      ▼
Model Evaluation
      │
      ▼
Model Comparison
      │
      ▼
Model Selection
      │
      ▼
Model Deployment
      │
      ▼
Interactive Dashboard

# 📌 Development Phases

- **Phase 1** — Data Understanding
- **Phase 2** — Exploratory Data Analysis
- **Phase 3** — Data Preprocessing
- **Phase 4** — Sliding Window & Forecast Target Creation
- **Phase 5** — Baseline Model (Linear Regression)
- **Phase 6** — Random Forest Evaluation
- **Phase 7** — Extra Trees Evaluation
- **Phase 8** — XGBoost Evaluation
- **Phase 9** — Model Comparison & Selection
- **Phase 10** — Dashboard Development
- **Phase 11** — Deployment Preparation


                                    🌿
                 SMART HYDROPONIC FORECASTING SYSTEM
──────────────────────────────────────────────────────────────────────────────

        ┌───────────────────────────────┐
        │      IoT Hydroponic Sensors    │
        │───────────────────────────────│
        │ 🌡 Temperature                 │
        │ 💧 Humidity                    │
        │ 🚰 Water Level                 │
        │ 🧪 TDS                         │
        │ ⚗ pH                          │
        └──────────────┬────────────────┘
                       │
                       ▼
        ┌───────────────────────────────┐
        │      Data Collection           │
        │───────────────────────────────│
        │ Multiple CSV Files             │
        │ Sensor Logging                 │
        └──────────────┬────────────────┘
                       │
                       ▼
        ┌───────────────────────────────┐
        │     Data Preprocessing         │
        │───────────────────────────────│
        │ ✔ Merge Dataset                │
        │ ✔ Cleaning                     │
        │ ✔ Sliding Window (60)          │
        │ ✔ Forecast Horizon (120 sec)   │
        └──────────────┬────────────────┘
                       │
                       ▼
        ┌───────────────────────────────┐
        │ Machine Learning Training      │
        │───────────────────────────────│
        │ Linear Regression ⭐           │
        │ Random Forest                  │
        │ Extra Trees                    │
        │ XGBoost                        │
        └──────────────┬────────────────┘
                       │
                       ▼
        ┌───────────────────────────────┐
        │     Forecast Prediction        │
        │───────────────────────────────│
        │ 🔮 Forecast TDS               │
        │ 🔮 Forecast pH                │
        │ 🔮 Forecast Water Level       │
        └──────────────┬────────────────┘
                       │
                       ▼
        ┌───────────────────────────────┐
        │   AI Recommendation Engine     │
        │───────────────────────────────│
        │ 🌱 Add Nutrient               │
        │ ⚗ Adjust pH                  │
        │ 💧 Refill Water              │
        └──────────────┬────────────────┘
                       │
                       ▼
        ┌───────────────────────────────┐
        │     Streamlit Dashboard        │
        │───────────────────────────────│
        │ 📡 Current Sensor             │
        │ 🔮 Forecast                   │
        │ 📊 Gauge                      │
        │ 📈 Trend Chart                │
        │ 🤖 Recommendation             │
        └───────────────────────────────┘
```
---

# ⚙ Installation

Clone repository

```bash
git clone https://github.com/arikosetyawan00/Smart-Hydroponic-ML.git
```

Go to project

```bash
cd Smart-Hydroponic-ML
```

Install packages

```bash
pip install -r requirements.txt
```

Run Streamlit

```bash
streamlit run dashboard/app.py
```

---

# 🛠 Technology Stack

- Python
- Streamlit
- Scikit-Learn
- Pandas
- NumPy
- Plotly
- Joblib
- XGBoost
- Git
- GitHub

---

# 🚀 Future Improvements

Planned improvements include:

- LSTM forecasting
- MQTT real-time communication
- FastAPI backend
- Database integration
- Automatic nutrient control
- Cloud deployment
- Mobile application
- Deep Learning forecasting

---

# 👨‍💻 Author

**Ariko Yahya Setyawan**

Physics Graduate | Machine Learning Enthusiast | IoT Developer

- GitHub: *(Add your GitHub URL)*
- LinkedIn: *(Add your LinkedIn URL)*
- Portfolio: *(Add your Portfolio URL)*

---

# ⭐ Acknowledgements

This project was developed as a personal portfolio to demonstrate practical skills in:

- Internet of Things (IoT)
- Machine Learning
- Time Series Forecasting
- Data Science
- Dashboard Development
- Smart Agriculture

- 🔗  https://smart-hydroponic-ml.streamlit.app/
