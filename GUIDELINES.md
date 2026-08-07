# TowerCool AI — Developer & Deployment Guidelines

## 1. Local Environment Setup

### Prerequisites
* **Python**: 3.10 or higher
* **Git**: Installed and configured
* **Virtual Environment**: Recommended (`venv` or `conda`)

### Step-by-Step Installation

1. **Clone the Repository:**
   ```bash
   git clone https://geoai-collabhub.com/git/kkbigbig.git
   cd kkbigbig
   ```

2. **Create & Activate Virtual Environment:**
   * **Windows (PowerShell):**
     ```powershell
     python -m venv venv
     .\venv\Scripts\activate
     ```
   * **macOS / Linux:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Launch Local Streamlit Dashboard:**
   ```bash
   streamlit run app/app.py
   ```
   The dashboard will automatically open at `http://localhost:8501`.

---

## 2. Project Directory Structure

```
kkbigbig/
├── app/                        # Streamlit web application & modules
│   ├── app.py                  # Main interactive dashboard
│   ├── map_utils.py            # Folium spatial risk map & tower registry
│   ├── simulator.py            # Load-shifting & OPEX/CO2 calculator logic
│   └── .streamlit/
│       └── config.toml         # Dark-mode theme configuration
├── data/                       # Processed datasets & ML predictions
│   └── predicted_temperatures.csv
├── models/                     # Serialized ML model artifacts
│   └── towercool_xgb_model.pkl
├── notebooks/                  # Data engineering & training Jupyter notebooks
│   └── towercool_data.ipynb
├── streamlit_app.py            # Root-level entry point for Streamlit Cloud
├── requirements.txt            # Pinned project dependencies
├── README.md                   # Project overview & quickstart
├── DOCUMENTATION.md            # Technical system architecture
├── REPORT.md                   # Project evaluation & ROI report
├── TEAM_PLAN.md                # Hackathon timeline & team responsibilities
└── GUIDELINES.md               # Developer & deployment guidelines
```

---

## 3. Coding & Modular Architecture Standards

1. **Modularity & Separation of Concerns:**
   * Keeps UI components inside `app/app.py`.
   * Spatial GIS and map generation helpers inside `app/map_utils.py`.
   * Simulation math and ROI calculator logic inside `app/simulator.py`.

2. **Import Conventions:**
   * Avoid hardcoded absolute paths. Use `os.path` dynamic path resolution relative to `__file__`.
   * Ensure `app/` and root directory are added to `sys.path` to maintain seamless imports locally and on Streamlit Cloud.

3. **Theme & Styling:**
   * Maintain the dark-mode aesthetic defined in `.streamlit/config.toml` (Primary: `#00D4FF` Cyan, Background: `#0A0E1A` Deep Navy).
   * Use standard risk color coding across all badges, popups, and legends:
     * 🟢 **Low Risk**: `< 30°C` (`#22c55e`)
     * 🟡 **Moderate Risk**: `30°C – 34°C` (`#f59e0b`)
     * 🔴 **Extreme Risk**: `≥ 35°C` (`#ef4444`)

---

## 4. Security & Streamlit Cloud Deployment Guidelines

### Pre-Deployment Security Checklist
- [ ] **No Hardcoded Secrets**: Ensure zero API keys, passwords, or private credentials exist in code or notebooks.
- [ ] **Data Sanitization**: Ensure datasets contain anonymized tower locations and aggregated network metrics (No PII).
- [ ] **Git Cleanup**: Verify `.gitignore` excludes `venv/`, temporary files, and local logs.

### Deploying to Streamlit Cloud
1. Push the finalized repository to GitHub (ensure it is accessible for judging).
2. Log in at [share.streamlit.io](https://share.streamlit.io).
3. Select **New App** and connect the `kkbigbig` repository.
4. Set **Main file path** to `streamlit_app.py`.
5. Click **Deploy**.

---

## 5. Team Roles & Contribution Workflow

* **Eugene (ML Lead)**: Manages satellite raster cleaning, 4D Feature Cube construction, XGBoost model training, and exporting prediction outputs to `data/`.
* **Weizhong (Frontend & Developer Lead)**: Manages repository structure, Streamlit web app, Folium interactive maps, simulator widgets, and deployment pipeline.
* **Wuey Yong (Pitch & Product Lead)**: Manages PDGS Canvas drafting, presentation slide deck alignment, bootcamp assessments, and demo video script/recording.