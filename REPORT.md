# TowerCool AI — Project Evaluation & Impact Report

## 1. Executive Summary

As 5G telecommunication networks expand across ASEAN metropolitan corridors, network infrastructure power requirements have surged. Equipment shelters housing high-power Baseband Units (BBUs) and backup batteries require continuous HVAC cooling. In tropical urban environments like Greater Kuala Lumpur, surrounding concrete retains heat overnight, creating persistent Urban Heat Islands (UHIs). Reactive cooling systems waste millions in electricity by operating at maximum capacity during peak tariff hours.

**TowerCool AI** resolves this structural inefficiency by applying spatial thermal intelligence to shift HVAC power demand to off-peak hours and reduce overall site electricity draw.

---

## 2. ASEAN Microclimate & UHI Problem Analysis

* **High Energy Draw:** HVAC units account for **45% to 55%** of a cell site's total operational electricity consumption.
* **Thermal Throttling & Downtime:** During intense afternoon solar radiation, internal shelter temperatures cross 35°C, causing 5G active antennas to automatically throttle transmission bandwidth to prevent permanent hardware damage.
* **Accelerated Battery Degradation:** Prolonged exposure to internal temperatures above 30°C reduces backup lithium-ion battery lifespans by up to **40%**, forcing premature capital expenditure (CAPEX) replacements.

---

## 3. Financial ROI & ESG Carbon Scorecard

| Performance Metric | Traditional Reactive Cooling | TowerCool AI Predictive Cooling | Overall Impact / Benefit |
| :--- | :--- | :--- | :--- |
| **HVAC Energy Draw** | Baseline (100%) | Reduced (75%–85%) | **15%–25% Monthly kWh Reduction** |
| **Peak Tariff Costs** | High (Cooling during heatwaves) | Optimized (Pre-cooling off-peak) | **20%–30% OPEX Cost Reduction** |
| **Daytime Network Throttling** | High Frequency | Zero Events | **100% Network SLA Adherence** |
| **Backup Battery Lifespan** | Accelerated Degradation | Extended Life | **Up to 40% Extension in Battery Lifespan** |
| **Scope 2 Carbon Footprint** | Unoptimized Grid Draw | Reduced Peak Energy Draw | **Direct Metric Ton CO₂ Offset** |

### Projected Financial Impact (Sample 50-Tower Site Network)
- **Monthly Electricity Savings**: ~RM 14,000 – RM 18,000 (USD $3,100 – $4,000)
- **Annual Cost Savings**: ~RM 170,000 – RM 210,000 per 50 sites
- **Annual Scope 2 CO₂ Offset**: ~170 to 220 metric tons CO₂e

---

## 4. Technical Validation & Prototype Capabilities

1. **ASEAN 4D Thermal Risk Map (`app/map_utils.py`):**
   - Color-coded thermal risk visualization (🟢 Low `<30°C`, 🟡 Moderate `30–34°C`, 🔴 Extreme `≥35°C`).
   - Interactive evidence popups featuring building density, elevation, and automated pre-cooling action alerts.

2. **Smart Traffic Load-Shifting Simulator (`app/simulator.py`):**
   - Simulates shifting 0%–30% of data traffic to adjacent cooler towers.
   - Achieves a simulated $3^\circ\text{C} - 5^\circ\text{C}$ temperature drop during peak thermal stress hours.

3. **OPEX & Carbon Savings Calculator (`app/simulator.py`):**
   - Dynamic parameter tuning (site count, power draw, tariff rate, HVAC reduction %).
   - Computes real-time financial savings and environmental carbon offset.

---

## 5. Responsible AI, Safety & Privacy Governance

* **Privacy & Security:** System processes aggregated cell tower coordinates and anonymized network traffic density. Zero subscriber Personal Identifiable Information (PII) or user location logs are collected.
* **Hardware Safety Override:** Physical bimetallic site thermostats remain active as hard physical overrides, ensuring safety even during network disconnection.
* **Explainable AI (XAI):** Feature importance rankings explain model predictions for each tower, ensuring NOC operators understand the environmental factors driving thermal risk alerts.