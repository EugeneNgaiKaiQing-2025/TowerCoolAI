# TowerCool AI — Technical System Documentation

## 1. System Architecture Pipeline

The **TowerCool AI** platform is built on an end-to-end spatiotemporal machine learning pipeline that ingests satellite thermal imagery, microclimate reanalysis forecasts, and urban morphology data to predict cellular equipment shelter temperatures and optimize HVAC cooling schedules.

```
 ┌─────────────────────────────────────────────────────────────────────────────┐
 │                            DATA INGESTION                                  │
 │   Satellite LST (Landsat 8/9, Sentinel-3) + ERA5 Weather + OpenStreetMap   │
 └──────────────────────────────────────┬──────────────────────────────────────┘
                                        │
                                        ▼
 ┌─────────────────────────────────────────────────────────────────────────────┐
 │                     SPATIAL HARMONIZATION ENGINE                            │
 │     Reprojection (EPSG:4326/UTM 47N) & Resampling to 300m Grid Cells       │
 └──────────────────────────────────────┬──────────────────────────────────────┘
                                        │
                                        ▼
 ┌─────────────────────────────────────────────────────────────────────────────┐
 │                         4D SPATIAL FEATURE CUBE                             │
 │    X (Longitude), Y (Latitude), Z (Density/Elev), T (Time-Series Weather)   │
 └──────────────────────────────────────┬──────────────────────────────────────┘
                                        │
                                        ▼
 ┌─────────────────────────────────────────────────────────────────────────────┐
 │                       SPATIOTEMPORAL GEOAI MODEL                            │
 │     XGBoost / LightGBM Regression (Predicts T_internal 6–12h ahead)        │
 └──────────────────────────────────────┬──────────────────────────────────────┘
                                        │
                                        ▼
 ┌─────────────────────────────────────────────────────────────────────────────┐
 │                      INTERACTIVE STREAMLIT DASHBOARD                        │
 │   ASEAN Risk Map · Trend Charts · Load Shift Simulator · ROI Calculator     │
 └─────────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Data Engineering & 4D Feature Cube Construction

Multi-source raster and vector data are harmonized into a standardized **4D Spatial Feature Cube**:

1. **Land Surface Temperature (LST):** Thermal infrared bands from Landsat-8/9 (TIRS) and Sentinel-3 (SLSTR) capture microclimate thermal anomalies and surface heat accumulation.
2. **Copernicus ERA5 Reanalysis:** Hourly ambient air temperature ($T_{\text{ambient}}$), relative humidity, solar irradiance ($W/m^2$), and surface wind vector components.
3. **Urban Infrastructure Density:** OpenStreetMap (OSM) building footprint area ratios, building height profiles, and proximity to asphalt heat sinks within a 300m buffer zone.
4. **Site Telemetry:** Hourly cell tower 4G/5G mobile traffic load curves ($0.0 - 1.0$) and hardware equipment heat output profiles.

---

## 3. GeoAI Machine Learning Engine

* **Model Architecture:** Gradient-Boosted Decision Trees (`XGBoost` & `LightGBM`).
* **Target Output:** Predict internal shelter temperature ($T_{\text{internal}}$) at horizon $t + 6h$ and $t + 12h$.
* **Feature Importance (SHAP Ranking):**
  1. $T_{\text{ambient}}$ Forecast (Hourly ambient temperature)
  2. Historical LST Thermal Anomaly (Urban Heat Island index)
  3. Urban Building Density Ratio (300m spatial buffer)
  4. Hourly Cell Traffic Load Ratio
* **Performance Evaluation Metrics:**
  * $R^2 \ge 0.85$
  * Mean Absolute Error ($\text{MAE}) < 1.2^\circ\text{C}$
  * Root Mean Square Error ($\text{RMSE}) < 1.5^\circ\text{C}$

---

## 4. Web Dashboard & Interactive Modules (`/app`)

The frontend application is built using **Streamlit**, **Folium**, and **Plotly**:

1. **`app/app.py` (Main Dashboard Interface):**
   - Renders hero banner, key performance metrics, and orchestrates dashboard sections.
   - Customized dark theme matching cyan (`#00D4FF`) and deep navy (`#0A0E1A`) branding.

2. **`app/map_utils.py` (ASEAN 4D Thermal Risk Map):**
   - Multi-tower spatial map with CartoDB Dark Matter tiles.
   - Categorizes cell site thermal risk:
     * 🟢 **Low Risk**: $< 30^\circ\text{C}$
     * 🟡 **Moderate Risk**: $30^\circ\text{C} - 34^\circ\text{C}$
     * 🔴 **Extreme Risk**: $\ge 35^\circ\text{C}$
   - Dynamic popups display tower ID, predicted temperature, urban building density, elevation, and automated pre-cooling recommendations.

3. **`app/simulator.py` (Optimization & Calculation Logic):**
   - **Smart Traffic Load-Shifting Simulator:** Simulates transferring $0\% - 30\%$ of data traffic load to adjacent cooler towers. Evaluates internal temperature drop at a rate of $\approx 0.04^\circ\text{C}$ per $1\%$ load shifted.
   - **OPEX & Carbon Savings Calculator:** Computes monthly/annual electricity bill savings (RM / USD) and Scope 2 $\text{CO}_2$ emissions reduction using real Malaysian grid emission factors ($0.585\text{ kg CO}_2\text{e/kWh}$) and TNB commercial tariffs.

---

## 5. Problem-Decision Boundaries (Claim Limits)

* **What System CAN Claim:**
  * Accurately forecasts shelter thermal stress 6–12 hours in advance.
  * Recommends automated off-peak pre-cooling schedules to exploit lower tariff rates and off-peak grid capacity.
  * Simulates network traffic load-shifting to reduce equipment heat buildup by $3^\circ\text{C} - 5^\circ\text{C}$.
* **What System CANNOT Claim:**
  * Does not replace physical HVAC hardware units.
  * Does not override safety bimetallic thermal cut-offs.
  * Does not execute direct hardware switching without telco API authentication.
