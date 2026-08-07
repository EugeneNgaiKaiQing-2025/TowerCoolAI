# 🚀 TowerCool AI: Team Action Plan & Checklist

> **Project Goal**: Complete the TowerCool AI prototype, dashboard, and pitch deck for final submission.
> **Team Members**: Eugene (ML Lead), Weizhong (Frontend & Developer Lead), Wuey Yong (Pitch & Product Lead)
> **Final Submission Deadline**: August 12, 9:00 PM GMT+8

## Phase 1: Mentor Consultation & Development Phase (Aug 6 – Aug 11)

### 👥 All Team Members (Shared Responsibilities)
- [ ] **Nominate Preferred Mentors**: Select up to 2 preferred mentors on CollabHub (Deadline: Before Aug 11).
- [ ] **Define Support Areas**: Identify and select specific areas needing guidance (e.g., *Data & Preparation, GeoAI Methods, Prototype & Validation, Presentation & Pitching*).
- [ ] **Write Mentor Description**: Draft a concise and specific description of TowerCool AI and outline current technical challenges so the mentor can prepare effectively.
- [ ] **Attend Consultation**: Participate in consultation sessions via the CollabHub module once assigned by the Secretariat.

### 🧠 Eugene (ML Lead)
**Focus**: Data Engineering, Spatial Feature Cube, and Machine Learning Model.
- **Aug 6 – Aug 8 (Data Ingestion & Cleaning)**
  - [ ] Download satellite Land Surface Temperature (LST) rasters.
  - [ ] Download ERA5 microclimate weather data.
  - [ ] Download OpenStreetMap urban building/density layers.
  - [ ] Reproject all spatial data to a common Coordinate Reference System (CRS).
- **Aug 9 – Aug 10 (Feature Cube & Model Training)**
  - [ ] Construct the 4D spatial Feature Cube (X, Y, Z, T).
  - [ ] Train ML model (XGBoost/LightGBM) to predict tower shelter temperatures 6–12 hours in advance.
- **Aug 11 (Evaluation & Outputs)**
  - [ ] Calculate and document model metrics ($R^2$, MAE, RMSE).
  - [ ] Export prediction output files (GeoJSON/CSV format) and hand them over to Weizhong for the frontend dashboard.

### 💻 Weizhong (Frontend & Developer Lead)
**Focus**: Repository Management, Web Dashboard MVP, and UI/UX Integration.
- **Aug 6 – Aug 8 (Repository Setup)**
  - [x] Initialize and clean up the `KKBigBig` Git repository structure (create folders: `/data`, `/models`, `/notebooks`, `/app`).
  - [x] Update and refine `README.md` with project overview and setup instructions.
- **Aug 9 – Aug 10 (Interactive Map Building)**
  - [x] Build the web dashboard MVP using Streamlit and Folium.
  - [x] Integrate the ASEAN 4D Thermal Risk Map with color-coded tower pins.
  - [x] Add interactive evidence popups for each tower pin.
- **Aug 11 (Simulators & Clean Code)**
  - [x] Implement the "Smart Traffic Load-Shifting Simulator" interactive button.
  - [x] Build the "OPEX & Carbon Savings Calculator" widget on the dashboard.
  - [x] Perform code cleanup, resolve dependencies, and finalize environment requirements (e.g., `requirements.txt`).


### 🎤 Wuey Yong (Pitch & Product Lead)
**Focus**: Product Vision, Pitch Deck, and Submission Canvas.
- **Aug 6 – Aug 8 (Problem Framing & Canvas Draft)**
  - [ ] Draft the core text for the Problem-Data-GeoAI Solution (PDGS) Canvas on CollabHub.
  - [ ] Ensure focus is explicitly on the Urban Heat Island problem and cell tower energy loss.
- **Aug 9 – Aug 10 (Slide Deck Creation)**
  - [ ] Build the presentation slide deck.
  - [ ] Align slides with key judging criteria: *Problem Relevance & Impact, Technical Implementation, Innovation & Creativity, and Data Utilization*.
- **Aug 11 (Bootcamp Assessment & Scripting)**
  - [ ] Verify that **all 3 team members** complete and submit required Bootcamp assessments on CollabHub (Deadline: 11:59 PM GMT+8).
  - [ ] Write the script for the video demo presentation.

---

## Phase 2: Submission Day (August 12)
> 🚨 **ABSOLUTE DEADLINE: 9:00 PM GMT+8**

### 🧠 Eugene (ML Lead)
- [ ] **Finalize Code & Data**: Verify that all trained model files, data preprocessing notebooks, and sample dataset files are finalized and pushed to the repository.
- [ ] **Documentation Sync**: Confirm that model evaluation metrics and data source citations are accurately reflected in the PDGS canvas and presentation slides.

### 💻 Weizhong (Frontend Lead)
- [ ] **Packaging & Security**: Package source code, notebooks, and application files into a ZIP/RAR archive OR verify that the Git repository is publicly accessible/viewable by judges.
  - *Critical Check: Ensure absolutely NO API keys, passwords, or sensitive credentials are included in the code.*
- [ ] **Prototype Testing**: Test the local or web-hosted prototype link thoroughly to ensure judges can open and run the demo smoothly without errors.

### 🎤 Wuey Yong (Pitch Lead)
- [ ] **Record & Upload Presentation**: Record a clear presentation video introducing the team, problem, GeoAI methodology, working prototype walkthrough, and expected business impact. 
- [ ] **Video Link**: Upload the video and ensure the link is publicly accessible.
- [ ] **Submit Canvas & Slides**: Fill in and double-check all sections of the PDGS Canvas. Upload the final PDF presentation slide deck on CollabHub.
- [ ] **Final Submission**: Complete all required declarations and submit the complete project package on CollabHub **before 9:00 PM GMT+8**.

---

## Phase 3: Live Pitching Session (August 13)

### 🎯 All Team Members
- [ ] **Live Pitch Session**: Be present, prepared, and ready for the Q&A session at **10:00 AM GMT+8**. 
  - *Tip: Eugene handles technical ML questions, Weizhong handles dashboard/deployment questions, and Wuey Yong handles business/impact questions.*
