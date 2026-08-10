# 🗼 TowerCool AI: Spatial Thermal Intelligence for 5G Base Station Resilience

> **Hackathon**: ASEAN GeoAI Fusion 2026  
> **Team**: KKBig (Eugene - ML Lead | Weizhong - Frontend & Dev Lead | Wuey Yong - Pitch & Product Lead)  
> **Domain**: Green Infrastructure, GeoAI, Telco Energy Optimization & Data Governance

---

## 📌 Project Overview

Cellular telecommunication base stations are the backbone of modern connectivity. However, industrial air conditioning units (HVACs) currently account for **45% to 55%** of a cell site's total electricity consumption. In tropical ASEAN urban centers (e.g., Greater Kuala Lumpur), the **Urban Heat Island (UHI) effect** forces these HVACs to operate continuously at peak grid rates. 

Beyond massive OPEX costs, extreme heat causes a critical **Connectivity Resilience** issue. Internal shelter temperatures exceeding 35°C trigger automated hardware bandwidth throttling, leading to network packet loss, degraded SLA, and premature backup battery degradation (up to 40% lifespan reduction)[cite: 1].

### 💡 The TowerCool AI Solution

**TowerCool AI** bridges spatial microclimate modeling and proactive telecom asset operations. By harmonizing multi-source satellite thermal imagery (Landsat-8/9 & Sentinel-3), Copernicus ERA5 weather reanalysis, OpenStreetMap (OSM) urban density, and live Open-Meteo REST APIs, we built a **5D Spatial Feature Cube (X, Y, Z, T, Traffic Load)**[cite: 1]. 

Powered by `XGBoost`, our GeoAI engine predicts shelter thermal stress 6 to 12 hours ahead[cite: 1], enabling Automated Pre-cooling and Smart Traffic Load-Shifting to protect the network lifeline.

---

## 🚀 Key Innovations & Features

* 🗺️ **ASEAN 4D Thermal Risk Map**: An interactive Folium map dynamically classifying 15 cell sites by SLA vulnerability (🟢 *Optimal*, 🟡 *Warning*, 🔴 *Critical: Outage Risk*).
* 📉 **Predictive Confidence Band Framework**: 24-hour predictive thermal forecasting with built-in model transparency. We provide a 95% Confidence Interval (±1.5°C) at the 6h horizon for automated triggers, and a 12h horizon for human-in-the-loop NOC reviews[cite: 1].
* 🔄 **Smart Traffic Load-Shifting Simulator**: When a tower faces thermal throttling (e.g., >30°C), our simulator allows NOC operators to shift 10%-30% of traffic[cite: 1]. It dynamically recalculates the temperature drop and **translates thermal relief into real-time Network Packet Loss reductions**.
* 🗼 **Automated Failover Routing**: The system doesn't just cut traffic; it spatially searches and automatically routes the shifted load to the nearest adjacent "Optimal/Low Risk" tower with available thermal capacity.
* 💰 **OPEX & Scope 2 Carbon Calculator**: An enterprise tool quantifying 15%-25% HVAC energy reductions into monthly/annual RM savings and Scope 2 CO₂ offsets (using Malaysia's 0.585 kg CO₂e/kWh emission factor)[cite: 1].

---

## 🔐 Data Governance & Federated Learning (FL) Architecture

To comply with ASEAN Telco Data Privacy and residency regulations, TowerCool AI is designed with an **Edge-to-Cloud Federated AI Pipeline**.
* **Zero PII Exposure**: Raw network traffic loads (which imply sensitive user density/location data) never leave the local Cell Site Edge.
* **FedAvg Implementation**: Local XGBoost instances train on the Baseband Unit (BBU) edge. Only encrypted model weight gradients are synced to the Central Aggregator in the cloud to update the Global Model.

*(Refer to our `towercool_data.ipynb` for the conceptual FL Secure Aggregation wrapper).*

---

## 🛠️ Technology Stack

* **Data Engineering & GIS:** Python (`GeoPandas`, `Rasterio`, `Shapely`), Google Earth Engine (GEE)[cite: 1].
* **GeoAI ML Engine:** `XGBoost`, `scikit-learn`, `Pandas`, `NumPy` ($R^2 \ge 0.85$, MAE $< 1.2^\circ\text{C}$)[cite: 1].
* **Live API Integration:** Open-Meteo Hourly REST API.
* **Frontend Web Dashboard:** `Streamlit`, `Folium`, `Plotly`[cite: 1].

---

## 💻 Local Development Setup

### Prerequisites
* Python 3.10+
* Git

### Step-by-Step Installation

```bash
# 1. Clone the repository
git clone [https://github.com/YOUR_USERNAME/kkbigbig.git](https://github.com/YOUR_USERNAME/kkbigbig.git)
cd kkbigbig

# 2. Create and activate a virtual environment
python -m venv venv
# Windows:
venv\Scripts\activate        
# macOS / Linux:
# source venv/bin/activate   

# 3. Install all dependencies
pip install -r requirements.txt

# 4. Launch the Streamlit dashboard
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
