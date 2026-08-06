# TowerCool AI: Spatial Thermal & Microclimate Intelligence for Base Station Energy Optimization

**Team:** KKBigBig  
**AGAIF Reference Code:** MY-599  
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
* **40%** extension in backup battery lifespans by preventing prolonged exposure above 30°C.