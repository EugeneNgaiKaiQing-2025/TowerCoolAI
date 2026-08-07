# TowerCool AI: Spatial Thermal & Microclimate Intelligence for Base Station Energy Optimization

**Team:** KKBig

**Target Domain:** Sustainability (Green Infrastructure & Energy Optimization) & Efficiency  

---

## 📌 Project Overview
Cellular base stations rely on concrete equipment shelters containing heat-generating electronics (Baseband Units, 5G Active Antennas, and backup battery banks). Heavy industrial air conditioners (HVACs) account for **45% to 55%** of total cell site electricity consumption. Existing HVAC controls run on reactive thermostats that only cool *after* internal temperatures spike. 

In dense ASEAN metropolitan environments, surrounding concrete traps heat overnight (**Urban Heat Island effect**), forcing HVACs to run 24/7 at peak power. This leads to massive power bills, thermal throttling (network slowdowns during heatwaves), and accelerated backup battery degradation.

**TowerCool AI** integrates multi-source satellite thermal imagery (Sentinel-3/Landsat LST), ERA5 microclimate weather forecasts, and OpenStreetMap urban density rasters to construct a **4D Spatial Feature Cube**. Using spatiotemporal machine learning (XGBoost/LightGBM), TowerCool AI predicts shelter thermal stress 6 to 12 hours in advance, triggering automated off-peak pre-cooling and simulated traffic load-shifting to curb peak grid energy draw.

---

## 🚀 Key Features
* **Interactive ASEAN 4D Thermal Risk Map:** Web-based spatial visualizer color-coding cell sites by thermal vulnerability (Green = Low Risk, Yellow = Moderate, Red = Extreme).
* **Predictive Pre-Cooling Trigger Engine:** Recommends optimal pre-cooling windows during off-peak energy hours before daytime heatwaves strike.
* **Smart Traffic Load-Shifting Simulator:** Simulates transferring 20% of network data load to adjacent cooler towers to drop internal shelter temperature by 3°C–5°C.
* **OPEX & Carbon Savings Calculator:** Tracks real-time estimated electricity reductions (kWh), financial savings (RM/USD), and Scope 2 CO2 emissions offset.

---

## 🛠️ Technology Stack
* **Data Engineering & GIS:** Python (`GeoPandas`, `Rasterio`, `Shapely`), Google Earth Engine (GEE), OpenStreetMap (OSM).
* **Machine Learning:** `scikit-learn`, `XGBoost`, `LightGBM`, `Pandas`, `NumPy`.
* **Frontend Dashboard:** `Streamlit`, `Folium`, `Leaflet.js`.
* **Repository:** CollabHub Git (`KKBigBig`).

---

## 🎯 Primary Value & Impact
* **15%–25%** direct HVAC electricity consumption savings.
* **0** daytime thermal throttling network downtime events.
* **15%–25%** direct HVAC electricity consumption savings.
* **0** daytime thermal throttling network downtime events.
* **40%** extension in backup battery lifespans by preventing prolonged exposure above 30°C.

---

## 🛠️ Local Development Setup

### Prerequisites
* Python 3.10 or higher
* Git

### Step-by-Step Installation

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/kkbigbig.git
cd kkbigbig

# 2. (Recommended) Create a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux

# 3. Install all dependencies
pip install -r requirements.txt

# 4. Launch the dashboard
streamlit run app/app.py
```

The dashboard will open automatically at **http://localhost:8501** in your browser.

### Repository Structure

```
kkbigbig/
├── app/
│   ├── app.py              # Main Streamlit dashboard
│   ├── map_utils.py        # Folium map helpers & tower registry
│   ├── simulator.py        # Load-shifting & savings calculator logic
│   └── .streamlit/
│       └── config.toml     # Dark-mode theme config
├── data/
│   └── predicted_temperatures.csv   # ML model output
├── models/
│   └── towercool_xgb_model.pkl      # Trained XGBoost model
├── notebooks/
│   └── towercool_data.ipynb         # Data processing & model training
├── streamlit_app.py        # Streamlit Cloud entry point
├── requirements.txt
├── README.md
├── DOCUMENTATION.md
├── REPORT.md
└── TEAM_PLAN.md
```

---

## ☁️ Streamlit Cloud Deployment

1. Push this repository to GitHub (ensure it is **public** for judges to view).
2. Go to [share.streamlit.io](https://share.streamlit.io) and log in with GitHub.
3. Click **New App** → select this repository.
4. Set **Main file path** to: `streamlit_app.py`
5. Click **Deploy** — the app will be live within ~2 minutes.

> ⚠️ **Security Note:** Ensure no API keys, passwords, or private tokens are committed to the repository before making it public.