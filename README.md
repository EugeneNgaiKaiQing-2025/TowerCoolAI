# TowerCool AI: Spatial Thermal & Microclimate Intelligence for Base Station Energy Optimization

> **Team**: KKBig | **Members**: Eugene (ML Lead), Weizhong (Frontend & Dev Lead), Wuey Yong (Pitch & Product Lead)  
> **Target Domain**: Green Infrastructure, GeoAI & Telecom Energy Optimization  
> **Repository**: [KKBigBig Git / CollabHub Repository](https://github.com/YOUR_USERNAME/kkbigbig)

---

## 📌 Project Overview

Cellular telecommunication base stations are the backbone of modern connectivity, housing high-power Baseband Units (BBUs), 5G Active Antenna Units (AAUs), and backup battery banks inside concrete equipment shelters. Industrial air conditioning units (HVACs) currently account for **45% to 55%** of a cell site's total electricity consumption. Existing HVAC management relies on **reactive mechanical thermostats** that only trigger cooling at maximum power *after* internal shelter temperatures spike above dangerous thresholds.

In tropical ASEAN urban centers (e.g., Greater Kuala Lumpur), dense concrete infrastructure traps daytime heat (**Urban Heat Island (UHI) effect**), forcing base station HVACs to operate continuously at peak grid electricity rates. This creates three critical industry pain points:
1. **Exorbitant Energy OPEX**: Massive electricity bills driven by running air conditioners at full power during peak tariff daytime hours.
2. **Network Thermal Throttling**: Equipment internal temperatures exceeding $35^\circ\text{C}$ trigger automated bandwidth throttling on 5G antennas to prevent permanent hardware melt-down, reducing overall network SLA quality.
3. **Premature Battery Degradation**: Prolonged exposure to ambient shelter temperatures $>30^\circ\text{C}$ degrades lithium-ion backup batteries by up to **40%**, accelerating costly CAPEX replacements.

### 💡 The TowerCool AI Solution

**TowerCool AI** bridges spatial microclimate modeling and predictive telecom asset operations. By harmonizing multi-source satellite thermal imagery (Landsat-8/9 & Sentinel-3 LST), Copernicus ERA5 weather reanalysis, and OpenStreetMap (OSM) urban building density rasters into a **4D Spatial Feature Cube $(X, Y, Z, T)$**, TowerCool AI leverages spatiotemporal machine learning (`XGBoost` & `LightGBM`) to:
* **Forecast Shelter Thermal Stress 6 to 12 Hours Ahead** ($R^2 \ge 0.85$, $\text{MAE} < 1.2^\circ\text{C}$).
* **Automate Off-Peak Pre-Cooling**: Pre-cool shelter microclimates during low-tariff night/early morning hours to store thermal capacity before heatwaves hit.
* **Simulate Dynamic Traffic Load-Shifting**: Transfer $10\% - 30\%$ network data traffic to adjacent cooler cell sites during extreme heat events, dropping internal equipment temperature by $3^\circ\text{C} - 5^\circ\text{C}$.

---

## 🚀 Key Features

* 🟢 **ASEAN 4D Thermal Risk Map (`app/map_utils.py`):** Interactive spatial map color-coding cell sites by thermal vulnerability (🟢 Low $<30^\circ\text{C}$, 🟡 Moderate $30-34^\circ\text{C}$, 🔴 Extreme $\ge 35^\circ\text{C}$) with automated pre-cooling action popups.
* 📈 **Predictive Temperature Trend Visualizer (`app/app.py`):** 24-hour forecasted internal shelter vs. ambient temperature curves with customizable thermal alert thresholds.
* 🔄 **Smart Traffic Load-Shifting Simulator (`app/simulator.py`):** Interactive slider allowing NOC operators to simulate transferring $0\% - 30\%$ network load, calculating immediate internal shelter temperature reductions ($0.04^\circ\text{C}$ per $1\%$ shifted).
* 💰 **OPEX & Scope 2 Carbon Calculator (`app/simulator.py`):** Enterprise calculator quantifying monthly & annual electricity cost savings (RM / USD) and Scope 2 $\text{CO}_2$ emissions reduction ($0.585\text{ kg CO}_2\text{e/kWh}$).

---

## 🛠️ Technology Stack

* **Data Engineering & GIS:** Python (`GeoPandas`, `Rasterio`, `Shapely`), Google Earth Engine (GEE), OpenStreetMap (OSM).
* **GeoAI Engine:** `scikit-learn`, `XGBoost`, `LightGBM`, `Pandas`, `NumPy`.
* **Frontend Web Dashboard:** `Streamlit`, `Folium`, `Plotly`, `Leaflet.js`.
* **Deployment:** `Streamlit Cloud` / `CollabHub`.

---

## 🎯 Value Proposition & Primary Impact

| Metric | Traditional Thermostat | TowerCool AI Solution | Impact & ROI |
| :--- | :--- | :--- | :--- |
| **HVAC Energy Draw** | Reactive 100% Baseline | Off-Peak Optimized | **15% – 25% kWh Monthly Reduction** |
| **Peak Electricity OPEX** | High Peak Tariff Draw | Shifted to Off-Peak Tariff | **20% – 30% OPEX Cost Reduction** |
| **Network SLA Performance** | Frequent Heat Throttling | Zero Heat Downtime | **100% SLA Bandwidth Guarantee** |
| **Backup Battery Lifespan** | Rapid Heat Degradation | Protected $<30^\circ\text{C}$ Environment | **Up to 40% Extension in Battery Life** |
| **Scope 2 Carbon Offset** | Unoptimized Power Grid Draw | Reduced Peak Thermal Draw | **~170–220 Metric Tons $\text{CO}_2\text{e}$ Offset / Year / 50 sites** |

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