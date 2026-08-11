"""
app.py — TowerCool AI Interactive Dashboard
Streamlit multi-section app with:
  1. ASEAN 4D Thermal Risk Map (Folium)
  2. Temperature Trend Analysis (Plotly)
  3. Smart Traffic Load-Shifting Simulator
  4. OPEX & Carbon Savings Calculator
"""
import numpy as np
import sys
import os

# ── Path resolution — works both locally and on Streamlit Cloud ─────────────
# Add BOTH the repo root (for `app.*` imports on Cloud)
# AND the app/ dir itself (for direct `map_utils` imports when running locally)
APP_DIR  = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.abspath(os.path.join(APP_DIR, ".."))
for _p in (ROOT_DIR, APP_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from streamlit_folium import st_folium

from map_utils import (
    build_folium_map,
    build_tower_summary,
    get_risk_level,
    get_tower_timeseries,
    get_traffic_curve,
    TOWER_REGISTRY,
    fetch_all_towers_weather,
    get_confidence_forecast,
)
from simulator import simulate_load_shift, calculate_savings, DEFAULT_RATE_RM, DEFAULT_SITE_KW

# ── Page config ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="TowerCool AI | Thermal Intelligence Dashboard",
    page_icon="🗼",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;800&display=swap');

    * { font-family: 'Inter', sans-serif; }

    .stApp { background: #0A0E1A; }

    /* Hero Banner */
    .hero-banner {
        background: linear-gradient(135deg, #0A0E1A 0%, #0d1f3c 50%, #0A0E1A 100%);
        border: 1px solid rgba(0,212,255,0.25);
        border-radius: 16px;
        padding: 32px 40px;
        margin-bottom: 28px;
        position: relative;
        overflow: hidden;
    }
    .hero-banner::before {
        content: '';
        position: absolute;
        top: -50%; left: -50%;
        width: 200%; height: 200%;
        background: radial-gradient(circle at 60% 40%, rgba(0,212,255,0.07) 0%, transparent 60%);
    }
    .hero-title {
        font-size: 2.4rem; font-weight: 800; margin: 0;
        background: linear-gradient(90deg, #00D4FF, #7B61FF);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    }
    .hero-subtitle {
        font-size: 1rem; color: #94a3b8; margin-top: 6px;
    }

    /* Metric cards */
    .metric-card {
        background: #111827;
        border: 1px solid rgba(0,212,255,0.2);
        border-radius: 12px;
        padding: 20px 24px;
        text-align: center;
    }
    .metric-value { font-size: 2rem; font-weight: 700; color: #00D4FF; }
    .metric-label { font-size: 0.85rem; color: #94a3b8; margin-top: 4px; }

    /* Section headers */
    .section-header {
        font-size: 1.3rem; font-weight: 700;
        color: #E2E8F0; margin: 8px 0 16px;
        padding-bottom: 8px;
        border-bottom: 2px solid rgba(0,212,255,0.3);
    }

    /* Risk badges */
    .badge-green  { background:#052e16; color:#22c55e; border:1px solid #22c55e; border-radius:8px; padding:4px 12px; font-weight:600; font-size:0.9rem; }
    .badge-yellow { background:#1c1008; color:#f59e0b; border:1px solid #f59e0b; border-radius:8px; padding:4px 12px; font-weight:600; font-size:0.9rem; }
    .badge-red    { background:#1c0a0a; color:#ef4444; border:1px solid #ef4444; border-radius:8px; padding:4px 12px; font-weight:600; font-size:0.9rem; }

    /* Result card */
    .result-card {
        background: linear-gradient(135deg, #111827, #0d1f3c);
        border: 1px solid rgba(0,212,255,0.3);
        border-radius: 14px;
        padding: 24px;
        margin-top: 16px;
    }
    .result-value { font-size: 1.8rem; font-weight: 700; color: #00D4FF; }
    .result-label { font-size: 0.85rem; color: #94a3b8; }

    /* Streamlit overrides */
    .stSlider > div > div { color: #00D4FF; }
    div[data-testid="metric-container"] {
        background: #111827;
        border: 1px solid rgba(0,212,255,0.2);
        border-radius: 12px;
        padding: 16px;
    }
    div[data-testid="stSidebar"] { background: #080C18 !important; }
</style>
""", unsafe_allow_html=True)


# ── Load Data ────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    data_path = os.path.join(ROOT_DIR, "data", "predicted_temperatures.csv")
    df = pd.read_csv(data_path, parse_dates=["datetime"])
    df = df.sort_values("datetime").reset_index(drop=True)
    return df


# ── Sidebar Controls ──────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🗼 TowerCool AI")
    st.markdown("**Spatial Thermal Intelligence**  \nfor Base Station Energy Optimization")
    st.divider()

    st.markdown("### 📡 Data & Telemetry Controls")
    data_mode = st.radio(
        "Data Stream Source",
        options=["💾 Historical Offline Dataset", "🌐 Live Open-Meteo REST API"],
        index=0,
        help="Switch between static GEE/ERA5 historical logs and real-time live Open-Meteo forecast REST API stream.",
    )

    traffic_surge_pct = st.slider(
        "⚡ Network Traffic Surge Anomaly",
        min_value=0,
        max_value=50,
        value=0,
        step=5,
        format="+%d%%",
        help="Simulate sudden traffic spikes (e.g., stadium concert, emergency events) on base station thermal stress.",
    )

    st.divider()

# Handle data source loading
anomaly_surge = traffic_surge_pct / 100.0
is_live_mode = "Live" in data_mode
live_weather_map = None

if is_live_mode:
    with st.spinner("📡 Fetching live weather for all 15 towers..."):
        live_weather_map = fetch_all_towers_weather()

    if live_weather_map and len(live_weather_map) > 0:
        df = load_data()  # historical df used only as fallback for missing towers
        st.toast(
            f"🌐 Live Open-Meteo stream active — {len(live_weather_map)}/15 towers updated",
            icon="📡",
        )
    else:
        df = load_data()
        live_weather_map = None
        st.sidebar.warning("⚠️ Live API unavailable — showing historical data.")
else:
    df = load_data()

tower_summary_df = build_tower_summary(
    df,
    anomaly_surge=anomaly_surge,
    live_weather_map=live_weather_map,
)

# Sidebar site status list
with st.sidebar:
    st.markdown("### 📍 Monitored Sites")
    for _, row in tower_summary_df.iterrows():
        badge_class = (
            "badge-green"  if "Optimal" in row["risk_label"] or "Low" in row["risk_label"] else
            "badge-yellow" if "Warning" in row["risk_label"] or "Moderate" in row["risk_label"] else
            "badge-red"
        )
        st.markdown(
            f"**{row['tower_id']}**  \n"
            f"<span class='{badge_class}'>{row['risk_emoji']} {row['risk_label']}</span>  \n"
            f"🌡️ {row['predicted_temp_c']:.2f}°C",
            unsafe_allow_html=True,
        )
        st.markdown("")
    st.divider()
    st.caption("Data: Landsat-8/9 LST · ERA5 · Open-Meteo API  \nModel: Spatial XGBoost ML · 5D Feature Cube")


# ── Hero Banner ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-banner">
    <h1 class="hero-title">🗼 TowerCool AI</h1>
    <p class="hero-subtitle">
        ASEAN Spatial Thermal & Microclimate Intelligence — National Connectivity Resilience & Predictive Optimization Dashboard (MCMC Ready)
    </p>
</div>
""", unsafe_allow_html=True)

# ── KPI Strip ────────────────────────────────────────────────────────────────
k1, k2, k3, k4 = st.columns(4)
with k1:
    st.metric("🏙️ Monitored Towers", len(tower_summary_df))
with k2:
    extreme = (tower_summary_df["risk_label"] == "Critical: Outage Risk").sum()
    st.metric("🔴 Sites at Outage Risk", int(extreme))
with k3:
    st.metric("🌡️ Max Predicted Temp", f"{tower_summary_df['predicted_temp_c'].max():.1f}°C")
with k4:
    st.metric("📡 Forecast Horizon", "6–12 Hours")

st.markdown("<br>", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════
# SECTION 1 — ASEAN 4D Thermal Risk Map
# ═══════════════════════════════════════════════════════════════════════════
st.markdown('<p class="section-header">🗺️ ASEAN 4D Thermal Risk Map</p>', unsafe_allow_html=True)

# ── Tower Search Bar ──────────────────────────────────────────────────────────
# Build lookup: display label → tower_id
_tower_search_opts = {
    tid: f"🗼 {tid}  ·  {TOWER_REGISTRY[tid]['name'].split('—')[1].strip()}"
    for tid in TOWER_REGISTRY
}
_display_to_id = {v: k for k, v in _tower_search_opts.items()}
_OVERVIEW_LABEL = "🔍 Search tower by ID or name…"
_search_options = [_OVERVIEW_LABEL] + list(_tower_search_opts.values())

searched_display = st.selectbox(
    "Tower Search",
    options=_search_options,
    index=0,
    label_visibility="collapsed",
    key="map_search_selectbox",
)

selected_search_tower = None
map_center  = [3.1200, 101.6500]
map_zoom    = 10

if searched_display != _OVERVIEW_LABEL:
    selected_search_tower = _display_to_id.get(searched_display)
    if selected_search_tower:
        _smeta   = TOWER_REGISTRY[selected_search_tower]
        map_center = [_smeta["lat"], _smeta["lon"]]
        map_zoom   = 14

# Info strip shown when a specific tower is selected
if selected_search_tower:
    _srow = tower_summary_df[tower_summary_df["tower_id"] == selected_search_tower].iloc[0]
    _badge = (
        "badge-green"  if _srow["risk_label"] == "Low Risk"     else
        "badge-yellow" if _srow["risk_label"] == "Moderate Risk" else
        "badge-red"
    )
    st.markdown(
        f"📍 Jumped to **{_srow['name']}** &nbsp;|&nbsp; "
        f"<span class='{_badge}'>{_srow['risk_emoji']} {_srow['risk_label']}</span> &nbsp; "
        f"🌡️ **{_srow['predicted_temp_c']:.2f}°C** &nbsp;|&nbsp; "
        f"🏗️ Density {int(_srow['building_density']*100)}% &nbsp;|&nbsp; "
        f"⛰️ Elevation {_srow['elevation_m']} m",
        unsafe_allow_html=True,
    )
else:
    st.caption("Color-coded thermal vulnerability pins. Click any tower for details and pre-cooling recommendations.")

folium_map = build_folium_map(
    tower_summary_df,
    selected_tower_id=selected_search_tower,
    map_center=map_center,
    zoom_start=map_zoom,
)
st_folium(folium_map, width=None, height=500, returned_objects=[])

st.markdown("<br>", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════
# SECTION 2 — Temperature Trend Chart
# ═══════════════════════════════════════════════════════════════════════════
header_col, select_col = st.columns([2.5, 1])
with header_col:
    st.markdown('<p class="section-header">📈 Predicted Internal Temperature Trend</p>', unsafe_allow_html=True)
with select_col:
    selected_trend_tower = st.selectbox(
        "Select Tower Site",
        options=list(TOWER_REGISTRY.keys()),
        format_func=lambda x: f"🗼 {x} ({TOWER_REGISTRY[x]['name'].split('—')[1].strip()})",
        key="trend_tower_selectbox"
    )

# In live mode, use this tower's own live weather for its trend chart
if is_live_mode and live_weather_map and selected_trend_tower in live_weather_map:
    trend_source_df = live_weather_map[selected_trend_tower]
else:
    trend_source_df = df

trend_df = get_tower_timeseries(trend_source_df, selected_trend_tower, anomaly_surge=anomaly_surge)
tower_meta = TOWER_REGISTRY[selected_trend_tower]

st.caption(f"Showing 24h predictive thermal forecast for **{tower_meta['name']}** (Elevation: {tower_meta['elevation_m']}m, Density: {int(tower_meta['building_density']*100)}%)")

# Add risk zone colour bands
fig = go.Figure()

# Risk zone fills
fig.add_hrect(y0=35, y1=45, fillcolor="rgba(239,68,68,0.08)",  line_width=0, annotation_text="Extreme Risk ≥35°C", annotation_position="top right")
fig.add_hrect(y0=30, y1=35, fillcolor="rgba(245,158,11,0.08)", line_width=0, annotation_text="Moderate 30–35°C",  annotation_position="top right")
fig.add_hrect(y0=0,  y1=30, fillcolor="rgba(34,197,94,0.05)",  line_width=0)

# Threshold lines
fig.add_hline(y=35, line_color="#ef4444", line_dash="dash", line_width=1, opacity=0.5)
fig.add_hline(y=30, line_color="#f59e0b", line_dash="dash", line_width=1, opacity=0.5)

# Ambient temperature (secondary)
fig.add_trace(go.Scatter(
    x=trend_df["datetime"], y=trend_df["ambient_temp_c"],
    name="Ambient Temp (°C)", mode="lines",
    line=dict(color="#7B61FF", width=1.5, dash="dot"),
    opacity=0.6,
))

# Predicted internal temp (primary)
fig.add_trace(go.Scatter(
    x=trend_df["datetime"], y=trend_df["predicted_internal_temp"],
    name=f"Predicted Temp: {selected_trend_tower} (°C)", mode="lines+markers",
    line=dict(color="#00D4FF", width=2.5),
    marker=dict(size=4, color="#00D4FF"),
    fill="tonexty",
    fillcolor="rgba(0,212,255,0.05)",
))

fig.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(17,24,39,0.6)",
    font=dict(color="#E2E8F0", family="Inter"),
    legend=dict(bgcolor="rgba(0,0,0,0)", bordercolor="rgba(0,212,255,0.2)", borderwidth=1),
    xaxis=dict(gridcolor="rgba(255,255,255,0.05)", title="Date / Time"),
    yaxis=dict(gridcolor="rgba(255,255,255,0.05)", title="Temperature (°C)", range=[22, 42]),
    hovermode="x unified",
    height=380,
    margin=dict(l=10, r=10, t=20, b=10),
)
st.plotly_chart(fig, use_container_width='stretch')

# ── SECTION 2c: Forecast Confidence Band Panel ────────────────────────────────
_conf = get_confidence_forecast(selected_trend_tower, tower_summary_df)
_c6, _c12 = _conf["6h"], _conf["12h"]

with st.expander("📊 Forecast Confidence Band — 6h vs 12h Accuracy Transparency", expanded=True):
    _conf_col1, _conf_col2 = st.columns(2)

    with _conf_col1:
        st.markdown(f"""
        <div style="background:#0d2d1a; border:2px solid #22c55e; border-radius:12px;
                    padding:20px; text-align:center;">
            <p style="color:#22c55e; font-size:0.7rem; margin:0 0 6px;
                      text-transform:uppercase; letter-spacing:1.5px; font-weight:600;">
                ⏱️ 6-Hour Forecast Window
            </p>
            <p style="color:#E2E8F0; font-size:2rem; font-weight:800; margin:0 0 4px;">
                {_c6['temp']:.1f}°C
            </p>
            <p style="color:#94a3b8; font-size:0.8rem; margin:0 0 10px;">
                CI: {_c6['ci_low']:.1f}°C – {_c6['ci_high']:.1f}°C &nbsp;(±{_c6['ci_width']:.1f}°C band)
            </p>
            <div style="background:#22c55e; color:#052e16; border-radius:8px;
                        padding:6px 16px; display:inline-block; font-weight:700; font-size:0.95rem;">
                ✅ {int(_c6['confidence'] * 100)}% Confidence
            </div>
            <p style="color:#64748b; font-size:0.75rem; margin:10px 0 0;">{_c6['action']}</p>
        </div>
        """, unsafe_allow_html=True)

    with _conf_col2:
        st.markdown(f"""
        <div style="background:#1c1008; border:2px solid #f59e0b; border-radius:12px;
                    padding:20px; text-align:center;">
            <p style="color:#f59e0b; font-size:0.7rem; margin:0 0 6px;
                      text-transform:uppercase; letter-spacing:1.5px; font-weight:600;">
                ⏱️ 12-Hour Forecast Window
            </p>
            <p style="color:#E2E8F0; font-size:2rem; font-weight:800; margin:0 0 4px;">
                {_c12['temp']:.1f}°C
            </p>
            <p style="color:#94a3b8; font-size:0.8rem; margin:0 0 10px;">
                CI: {_c12['ci_low']:.1f}°C – {_c12['ci_high']:.1f}°C &nbsp;(±{_c12['ci_width']:.1f}°C band)
            </p>
            <div style="background:#f59e0b; color:#451a03; border-radius:8px;
                        padding:6px 16px; display:inline-block; font-weight:700; font-size:0.95rem;">
                ⚠️ {int(_c12['confidence'] * 100)}% Confidence
            </div>
            <p style="color:#64748b; font-size:0.75rem; margin:10px 0 0;">{_c12['action']}</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div style="margin-top:14px; padding:10px 14px; background:rgba(0,212,255,0.05);
                border-left:3px solid #00D4FF; border-radius:4px;">
        <p style="margin:0; color:#94a3b8; font-size:0.82rem; line-height:1.6;">
            💡 <b style="color:#00D4FF;">Confidence Band Framework:</b>
            Prediction accuracy naturally degrades over longer horizons due to compound weather variability.
            The 6h window (±1.5°C CI) is suitable for <b>automated cooling triggers</b>,
            while the 12h window (±4.0°C CI) should inform <b>human-reviewed pre-cooling schedules</b>.
            Wider confidence intervals = honest uncertainty, not model weakness.
        </p>
    </div>
    """, unsafe_allow_html=True)

# ── SECTION 2b: Dual-Peak Traffic Load Chart ─────────────────────────────────
# Shows the multi-peak diurnal traffic load curve for the selected tower,
# with the NOC anomaly surge injection visible as a highlighted overlay.
with st.expander(
    f"📡 Dual-Peak Traffic Load Profile — {selected_trend_tower} "
    f"({'Weekday' if pd.Timestamp.now().dayofweek < 5 else 'Weekend'})",
    expanded=True,
):
    cur_day = pd.Timestamp.now().dayofweek
    hours   = list(range(24))
    # Baseline curve (no surge)
    baseline_loads  = get_traffic_curve(selected_trend_tower, day_of_week=cur_day, anomaly_surge=0.0)
    # Surge-applied curve
    surge_loads     = get_traffic_curve(selected_trend_tower, day_of_week=cur_day, anomaly_surge=anomaly_surge)
    hour_labels     = [f"{h:02d}:00" for h in hours]

    traffic_fig = go.Figure()

    # Baseline fill
    traffic_fig.add_trace(go.Scatter(
        x=hour_labels, y=baseline_loads,
        name="Baseline Traffic Load", mode="lines",
        line=dict(color="#7B61FF", width=2),
        fill="tozeroy",
        fillcolor="rgba(123,97,255,0.10)",
    ))

    # Surge overlay (only visible when anomaly_surge > 0)
    if anomaly_surge > 0:
        traffic_fig.add_trace(go.Scatter(
            x=hour_labels, y=surge_loads,
            name=f"+ {traffic_surge_pct}% Surge Anomaly", mode="lines",
            line=dict(color="#f59e0b", width=2.5, dash="dot"),
            fill="tonexty",
            fillcolor="rgba(245,158,11,0.12)",
        ))

    # Vertical line at current hour (use integer index for categorical x-axis)
    cur_hour = pd.Timestamp.now().hour
    traffic_fig.add_vline(
        x=cur_hour,
        line_color="#00D4FF", line_dash="dash", line_width=1.5,
        annotation_text=f"Now ({cur_hour:02d}:00)",
        annotation_font_color="#00D4FF",
    )

    traffic_fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(17,24,39,0.6)",
        font=dict(color="#E2E8F0", family="Inter"),
        legend=dict(bgcolor="rgba(0,0,0,0)", bordercolor="rgba(0,212,255,0.2)", borderwidth=1),
        xaxis=dict(
            gridcolor="rgba(255,255,255,0.05)",
            title="Hour of Day",
            tickangle=-45,
        ),
        yaxis=dict(
            gridcolor="rgba(255,255,255,0.05)",
            title="Network Traffic Load (0–1.0)",
            range=[0, 1.05],
            tickformat=".0%",
        ),
        hovermode="x unified",
        height=280,
        margin=dict(l=10, r=10, t=10, b=40),
    )
    st.plotly_chart(traffic_fig, use_container_width=True)
    profile_type = (
        "Commercial Dual-Peak (Business + Evening)" if any(
            k in tower_meta['name'] for k in ["Bukit Bintang", "Bangsar", "Chow Kit", "Mont Kiara"]
        ) else
        "Residential Dual-Peak (Morning Commute + Evening Streaming)" if any(
            k in tower_meta['name'] for k in ["Petaling", "Cheras", "Ampang", "Damansara"]
        ) else "Tech / Industrial Corridor (Single Broad Peak)"
    )
    st.caption(
        f"📊 **Site Profile**: {profile_type} · "
        f"Traffic surge anomaly: **+{traffic_surge_pct}%** (set via sidebar NOC controller) · "
        f"Peak traffic load feeds directly into XGBoost 5D feature vector → temperature prediction."
    )

st.markdown("<br>", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════
# SECTION 3 — Smart Traffic Load-Shifting Simulator
# ═══════════════════════════════════════════════════════════════════════════
st.markdown('<p class="section-header">🔄 Smart Traffic Load-Shifting Simulator</p>', unsafe_allow_html=True)
st.caption(
    "Simulate transferring network traffic load to adjacent cooler towers. "
    "Each 1% load shift reduces internal shelter temperature by ~0.04°C."
)

sim_col1, sim_col2 = st.columns([1, 1], gap="large")

with sim_col1:
    st.markdown("**Select Target Tower**")
    selected_tower_id = st.selectbox(
        "Tower", tower_summary_df["tower_id"].tolist(), label_visibility="collapsed"
    )
    selected_row = tower_summary_df[tower_summary_df["tower_id"] == selected_tower_id].iloc[0]
    selected_temp = float(selected_row["predicted_temp_c"])
    _, _, sel_emoji = get_risk_level(selected_temp)

    st.markdown(f"**Current Predicted Temp:** `{selected_temp:.2f}°C` {sel_emoji}")
    st.markdown(f"**Risk Level:** {selected_row['risk_emoji']} {selected_row['risk_label']}")

    st.markdown("<br>", unsafe_allow_html=True)
    load_shift_pct = st.slider(
        "📡 Traffic Load to Transfer (%)",
        min_value=0, max_value=30, value=10, step=1,
        help="Max 30% — limited by adjacent tower radio capacity"
    )

with sim_col2:
    sim_result = simulate_load_shift(selected_temp, load_shift_pct)

    # ==========================================
    # 🌟 New Logic: Find the Nearest Healthy Neighbor Tower (Failover)
    # ==========================================
    target_lat = selected_row["lat"]
    target_lon = selected_row["lon"]

    # Filter all other towers currently in a safe state (Low Risk / Optimal)
    healthy_towers = tower_summary_df[
        (tower_summary_df["tower_id"] != selected_tower_id) &
        (tower_summary_df["risk_label"].str.contains("Low|Optimal", case=False, na=False))
    ].copy()

    if not healthy_towers.empty:
        # Calculate simple Euclidean distance using latitude and longitude
        healthy_towers["distance"] = np.sqrt(
            (healthy_towers["lat"] - target_lat) ** 2 +
            (healthy_towers["lon"] - target_lon) ** 2
        )

        # Find the nearest healthy tower
        best_neighbor = healthy_towers.loc[healthy_towers["distance"].idxmin()]

        failover_text = (
            f"🗼 <b>{best_neighbor['name']}</b><br>"
            f"Current Temp: "
            f"<span style='color:#22c55e;'>"
            f"{best_neighbor['predicted_temp_c']}°C"
            f"</span> "
            f"(Safe to absorb +{load_shift_pct}% load)"
        )
    else:
        failover_text = (
            "⚠️ <i>No nearby optimal towers available. "
            "External physical cooling required.</i>"
        )

    # ==========================================

    # Determine badge color based on risk classification
    badge_class = (
        "badge-green"
        if "Optimal" in sim_result["new_risk"] or "Low" in sim_result["new_risk"]
        else "badge-yellow"
        if "Warning" in sim_result["new_risk"] or "Moderate" in sim_result["new_risk"]
        else "badge-red"
    )

    # Estimate network packet loss
    def estimate_packet_loss(temp):
        if temp >= 35:
            return "45% (Hardware Throttling)"
        elif temp >= 30:
            return "12% (Thermal Stress)"
        return "0% (Stable)"

    current_loss = estimate_packet_loss(selected_temp)
    new_loss = estimate_packet_loss(sim_result["new_temp_c"])

    html_content = f"""<div class="result-card" style="margin-bottom: 32px;">
<p style="color:#94a3b8; margin:0 0 16px; font-size:0.85rem; font-weight:600;">SIMULATION RESULT</p>

<p style="margin:0 0 4px; color:#E2E8F0;">Temperature After Load Shift</p>
<p class="result-value" style="margin:0 0 4px;">{sim_result['new_temp_c']:.2f}°C</p>
<p style="color:#22c55e; font-size:0.95rem; margin:0 0 16px;">▼ {sim_result['temp_drop_c']:.2f}°C reduction</p>

<hr style="border-color:rgba(0,212,255,0.15); margin:16px 0;">

<p style="margin:0 0 6px; color:#94a3b8; font-size:0.85rem;">Network Packet Loss Estimate</p>
<p style="margin:0 0 16px; color:#E2E8F0; font-size:1.1rem; font-weight:600;">
<span style="text-decoration: line-through; color:#ef4444; font-size:0.9rem;">{current_loss}</span> 
<span style="color:#00D4FF;"> ➔ {new_loss}</span>
</p>

<p style="margin:0 0 10px; color:#94a3b8; font-size:0.85rem;">New Service Classification</p>
<div style="margin-bottom: 16px;"><span class="{badge_class}">{sim_result['new_risk_emoji']} {sim_result['new_risk']}</span></div>

<hr style="border-color:rgba(0,212,255,0.15); margin:16px 0;">

<p style="margin:0 0 8px; color:#00D4FF; font-size:0.85rem;">🔄 Automated Load-Balancing Target</p>
<p style="margin:0; font-size:0.9rem; color:#E2E8F0; line-height:1.6;">Traffic routed to:<br> {failover_text}</p>
</div>
<br>"""

    st.markdown(html_content, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════
# SECTION 4 — OPEX & Carbon Savings Calculator
# ═══════════════════════════════════════════════════════════════════════════
st.markdown('<p class="section-header">🌱 National ESG & Telco Incentive Calculator</p>', unsafe_allow_html=True)
st.caption("Track Telco compliance with national Scope 2 carbon reduction goals. OPEX savings serve as the B2B financial incentive for nationwide adoption.")

calc_col1, calc_col2 = st.columns([1, 1], gap="large")

with calc_col1:
    st.markdown("**Configure Your Network**")
    num_towers = st.number_input(
        "Number of Cell Sites", min_value=1, max_value=10000, value=50, step=1
    )
    site_power_kw = st.number_input(
        "Site Power Draw (kW per site)", min_value=1.0, max_value=50.0,
        value=DEFAULT_SITE_KW, step=0.5
    )
    savings_pct = st.slider(
        "Expected HVAC Savings (%)", min_value=10, max_value=30, value=20, step=1,
        help="TowerCool AI typically achieves 15–25% HVAC energy reduction"
    ) / 100
    rate_rm = st.number_input(
        "Electricity Tariff (RM/kWh)", min_value=0.10, max_value=1.50,
        value=DEFAULT_RATE_RM, step=0.001, format="%.3f"
    )

with calc_col2:
    result = calculate_savings(
        num_towers=int(num_towers),
        site_power_kw=float(site_power_kw),
        savings_pct=float(savings_pct),
        rate_rm_per_kwh=float(rate_rm),
    )

    st.markdown(f"""
    <div class="result-card">
        <p style="color:#94a3b8; margin:0 0 16px; font-size:0.85rem;">📊 MONTHLY SAVINGS ESTIMATE</p>
        <div style="display:grid; grid-template-columns:1fr 1fr; gap:16px; margin-bottom:16px;">
            <div>
                <p class="result-value">RM {result['rm_saved_monthly']:,.0f}</p>
                <p class="result-label">Cost Savings / Month</p>
            </div>
            <div>
                <p class="result-value" style="color:#22c55e;">{result['co2_ton_saved_monthly']:.1f} t</p>
                <p class="result-label">CO₂ Offset / Month</p>
            </div>
        </div>
        <div style="display:grid; grid-template-columns:1fr 1fr; gap:16px; margin-bottom:16px;">
            <div>
                <p class="result-value" style="color:#7B61FF;">{result['saved_kwh_total']:,.0f}</p>
                <p class="result-label">kWh Saved / Month</p>
            </div>
            <div>
                <p class="result-value" style="color:#f59e0b;">USD {result['usd_saved_monthly']:,.0f}</p>
                <p class="result-label">USD Equivalent / Month</p>
            </div>
        </div>
        <hr style="border-color:rgba(0,212,255,0.15); margin:12px 0;">
        <p style="color:#94a3b8; margin:0 0 8px; font-size:0.85rem;">📅 ANNUALIZED IMPACT</p>
        <p style="margin:0; font-size:1rem; color:#E2E8F0;">
            <b style="color:#00D4FF">RM {result['annual_rm_saved']:,.0f}</b> saved &nbsp;|&nbsp;
            <b style="color:#22c55e">{result['annual_co2_ton_saved']:.1f} metric tons</b> CO₂ offset
        </p>
        <p style="margin:6px 0 0; font-size:0.8rem; color:#64748b;">
            Across {num_towers} sites · {int(savings_pct*100)}% HVAC reduction · RM{rate_rm:.3f}/kWh tariff
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════
# SECTION 5 — Data Governance & Federated Learning Architecture
# ═══════════════════════════════════════════════════════════════════════════
st.markdown('<p class="section-header">🔐 Data Governance & Federated Learning (FL) Architecture</p>', unsafe_allow_html=True)
st.caption("Ensuring ASEAN Telco Data Privacy compliance. No raw subscriber traffic data leaves the local cell site.")

fl_html_content = f"""<div style="background: linear-gradient(135deg, #0d1f3c, #080C18); border: 1px solid rgba(0,212,255,0.2); border-radius: 12px; padding: 24px; text-align: center; margin-bottom: 32px;">
<p style="color:#00D4FF; font-weight:600; font-size:1.1rem; margin-bottom:24px;">Edge-to-Cloud Federated AI Pipeline</p>
<div style="display:flex; justify-content:space-between; align-items:center; gap:16px;">
<div style="background:#111827; border:1px solid #475569; padding:16px; border-radius:8px; width:30%;">
<p style="margin:0 0 8px; font-size:1.6rem;">🗼</p>
<p style="color:#E2E8F0; font-weight:600; font-size:0.9rem; margin:0 0 4px;">Cell Site Edge</p>
<p style="color:#94a3b8; font-size:0.75rem; margin:0; line-height:1.4;">Local XGBoost trains on raw traffic logs.</p>
</div>
<div style="color:#22c55e; font-size:0.8rem; font-weight:bold; line-height:1.5;">
Model Weights Only <br> ────────➔
</div>
<div style="background:#0d2d1a; border:1px solid #22c55e; padding:16px; border-radius:8px; width:35%; box-shadow: 0 0 15px rgba(34,197,94,0.15);">
<p style="margin:0 0 8px; font-size:1.6rem;">☁️</p>
<p style="color:#22c55e; font-weight:700; font-size:1rem; margin:0 0 4px;">Central Aggregator</p>
<p style="color:#a7f3d0; font-size:0.8rem; margin:0;">Secure Aggregation (Zero PII)</p>
</div>
<div style="color:#00D4FF; font-size:0.8rem; font-weight:bold; line-height:1.5;">
Global Model <br> ⬅────────
</div>
<div style="background:#111827; border:1px solid #475569; padding:16px; border-radius:8px; width:30%;">
<p style="margin:0 0 8px; font-size:1.6rem;">🗼</p>
<p style="color:#E2E8F0; font-weight:600; font-size:0.9rem; margin:0 0 4px;">Cell Site Edge</p>
<p style="color:#94a3b8; font-size:0.75rem; margin:0; line-height:1.4;">Local XGBoost receives global updates.</p>
</div>
</div>
<p style="color:#94a3b8; font-size:0.85rem; margin:24px 0 0; text-align:left; line-height:1.6;">
<b style="color:#E2E8F0;">Why this matters:</b> Telco network traffic contains highly sensitive user density metadata. By implementing a Federated Learning (FedAvg) approach, TowerCool AI pushes the thermal inference model directly to the Baseband Unit (BBU) edge. We only sync encrypted weight gradients back to the cloud, guaranteeing <b>100% compliance with data residency regulations</b> while maintaining global model accuracy.
</p>
</div>"""

st.markdown(fl_html_content, unsafe_allow_html=True)

# ── Footer ───────────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center; padding:20px; border-top:1px solid rgba(0,212,255,0.15); margin-top:16px;">
    <p style="color:#475569; font-size:0.8rem; margin:0;">
        TowerCool AI · Team KKBig · Hackathon 2026 &nbsp;|&nbsp;
        Data: Landsat-8/9 · ERA5 · OSM &nbsp;|&nbsp;
        Model: XGBoost · MAE &lt; 1.2°C · R² &gt; 0.85
    </p>
</div>
""", unsafe_allow_html=True)


