# TowerCool AI — Technical System Documentation

## 1. System Architecture Pipeline
* **Data Sources:** Landsat-8/9 & Sentinel-3 (LST), Copernicus ERA5 Weather, OpenStreetMap Building Layers, Simulated Cell Site Telemetry.
* **Spatial Harmonization Engine:** Reprojection to CRS EPSG:4326 / UTM Zone 47N; Spatial Resampling to 300m x 300m Grid Cells.
* **4D Feature Cube (X, Y, Z, T):** Spatial (X,Y), Density/Elevation (Z), Time-Series Weather (T).
* **Spatiotemporal GeoAI Model:** XGBoost / LightGBM Regression Engine (Evaluation: MAE < 1.2°C, R² > 0.85).
* **Interactive Dashboard:** Web GIS Map, Pre-Cooling Engine, Load-Shift Simulator, ROI Calculator.

---

## 2. Data Engineering & 4D Feature Cube Construction
Multi-source raster and vector layers are harmonized into a standardized **4D Spatial Feature Cube**:
1. **Land Surface Temperature (LST):** Satellite thermal bands from Landsat-8/9 and Sentinel-3 capture surface thermal anomalies.
2. **Copernicus ERA5 Reanalysis:** Hourly ambient air temperature, relative humidity, solar irradiance, and surface wind speed.
3. **Urban Infrastructure Density:** OpenStreetMap building footprint area ratios and proximity to asphalt heat sinks within a 300m buffer.
4. **Site Telemetry:** Hourly cell tower 4G/5G mobile traffic load curves and equipment heat output profiles.

---

## 3. GeoAI Machine Learning Engine
* **Model Class:** Gradient-Boosted Decision Trees (`XGBoost` & `LightGBM`).
* **Objective:** Predict internal shelter temperature (T_internal) at t + 6h and t + 12h.
* **Feature Importance (SHAP Ranking):** Ambient Forecast (T_ambient) > Historical LST Anomaly > Building Surface Density > Hourly Traffic Load.
* **Performance Target:** MAE < 1.2°C, RMSE < 1.5°C, R² > 0.85.

---

## 4. Problem-Decision Boundaries (Claim Limits)
* **What System CAN Claim:** Accurately forecasts shelter thermal stress 6–12h ahead; recommends automated pre-cooling schedules during off-peak electricity hours; simulates traffic load-shifting to reduce heat buildup by 3°C–5°C.
* **What System CANNOT Claim:** Does not replace physical HVAC units; does not bypass hardware safety cut-offs; does not execute circuit switching without telco API integration.
