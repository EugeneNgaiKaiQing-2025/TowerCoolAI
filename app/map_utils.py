"""
map_utils.py — TowerCool AI Map Helper Functions
Generates Folium maps with color-coded thermal risk pins and evidence popups.
"""

import folium
import pandas as pd

# ── Risk thresholds (°C) ────────────────────────────────────────────────────
RISK_LOW_MAX    = 30.0   # Green  : < 30°C
RISK_MOD_MAX    = 34.0   # Yellow : 30–34°C
                          # Red    : ≥ 35°C

# ── Simulated multi-tower registry ─────────────────────────────────────────
# Five realistic cell-tower sites across Greater Kuala Lumpur / ASEAN
TOWER_REGISTRY = {
    "KL_TOWER_001": {
        "name": "KL Tower 001 — Bukit Bintang",
        "lat": 3.1478,
        "lon": 101.7128,
        "building_density": 0.87,
        "elevation_m": 68,
    },
    "KL_TOWER_002": {
        "name": "KL Tower 002 — Petaling Jaya",
        "lat": 3.1073,
        "lon": 101.6067,
        "building_density": 0.72,
        "elevation_m": 52,
    },
    "KL_TOWER_003": {
        "name": "KL Tower 003 — Chow Kit",
        "lat": 3.1637,
        "lon": 101.6986,
        "building_density": 0.91,
        "elevation_m": 44,
    },
    "KL_TOWER_004": {
        "name": "KL Tower 004 — Subang Jaya",
        "lat": 3.0563,
        "lon": 101.5851,
        "building_density": 0.65,
        "elevation_m": 38,
    },
    "KL_TOWER_005": {
        "name": "KL Tower 005 — Ampang",
        "lat": 3.1489,
        "lon": 101.7617,
        "building_density": 0.78,
        "elevation_m": 91,
    },
}

# Synthetic temperature offsets for simulated towers (relative to KL_TOWER_001)
TOWER_TEMP_OFFSETS = {
    "KL_TOWER_001": 0.0,
    "KL_TOWER_002": -1.8,
    "KL_TOWER_003": +1.2,
    "KL_TOWER_004": -2.5,
    "KL_TOWER_005": +0.6,
}


def get_tower_timeseries(df: pd.DataFrame, tower_id: str) -> pd.DataFrame:
    """
    Returns time-series dataframe for the given tower_id by applying its temperature offset.
    """
    tower_df = df.copy()
    offset = TOWER_TEMP_OFFSETS.get(tower_id, 0.0)
    tower_df["predicted_internal_temp"] = (tower_df["predicted_internal_temp"] + offset).round(2)
    tower_df["tower_id"] = tower_id
    return tower_df



def get_risk_level(temp: float) -> tuple[str, str, str]:
    """
    Returns (risk_label, hex_color, emoji) based on predicted internal temperature.
    """
    if temp < RISK_LOW_MAX:
        return "Low Risk", "#22c55e", "🟢"
    elif temp < RISK_MOD_MAX:
        return "Moderate Risk", "#f59e0b", "🟡"
    else:
        return "Extreme Risk", "#ef4444", "🔴"


def get_precooling_recommendation(temp: float, hour: int) -> str:
    """
    Returns a pre-cooling action recommendation string.
    """
    if temp >= RISK_MOD_MAX:
        if 0 <= hour <= 6:
            return "⚡ Trigger off-peak pre-cooling NOW (low tariff window active)"
        else:
            return "⚠️ Schedule pre-cooling for tonight 01:00–05:00 off-peak window"
    elif temp >= RISK_LOW_MAX:
        return "📋 Monitor closely — consider pre-cooling if forecast worsens"
    else:
        return "✅ Nominal — no pre-cooling required"


def build_tower_summary(df: pd.DataFrame) -> pd.DataFrame:
    """
    Builds a per-tower summary row (latest predicted temp) for all 5 towers.
    Uses KL_TOWER_001 real data + synthetic offsets for the remaining towers.
    """
    # Get the latest reading from real data
    latest_real = df.sort_values("datetime").iloc[-1]
    base_temp   = float(latest_real["predicted_internal_temp"])
    base_hour   = int(latest_real["hour_of_day"])

    rows = []
    for tower_id, meta in TOWER_REGISTRY.items():
        offset   = TOWER_TEMP_OFFSETS[tower_id]
        pred_temp = round(base_temp + offset, 2)
        risk_label, color, emoji = get_risk_level(pred_temp)
        recommendation = get_precooling_recommendation(pred_temp, base_hour)
        rows.append({
            "tower_id":           tower_id,
            "name":               meta["name"],
            "lat":                meta["lat"],
            "lon":                meta["lon"],
            "building_density":   meta["building_density"],
            "elevation_m":        meta["elevation_m"],
            "predicted_temp_c":   pred_temp,
            "risk_label":         risk_label,
            "risk_color":         color,
            "risk_emoji":         emoji,
            "recommendation":     recommendation,
            "hour":               base_hour,
        })
    return pd.DataFrame(rows)


def build_folium_map(tower_df: pd.DataFrame) -> folium.Map:
    """
    Builds and returns a Folium map with color-coded tower pins and popups.
    """
    # Centre on KL
    m = folium.Map(
        location=[3.1200, 101.6700],
        zoom_start=11,
        tiles="CartoDB dark_matter",
    )

    for _, row in tower_df.iterrows():
        popup_html = f"""
        <div style="font-family: Arial, sans-serif; min-width: 240px; padding: 4px;">
            <h4 style="margin:0 0 6px; color:#00D4FF;">{row['risk_emoji']} {row['name']}</h4>
            <table style="width:100%; font-size:13px; border-collapse:collapse;">
                <tr><td><b>Tower ID</b></td><td>{row['tower_id']}</td></tr>
                <tr><td><b>Predicted Temp</b></td>
                    <td style="color:{row['risk_color']}; font-weight:bold;">
                        {row['predicted_temp_c']}°C
                    </td>
                </tr>
                <tr><td><b>Risk Level</b></td>
                    <td style="color:{row['risk_color']}; font-weight:bold;">
                        {row['risk_label']}
                    </td>
                </tr>
                <tr><td><b>Building Density</b></td><td>{int(row['building_density']*100)}%</td></tr>
                <tr><td><b>Elevation</b></td><td>{row['elevation_m']} m</td></tr>
            </table>
            <hr style="margin:8px 0; border-color:#333;">
            <p style="font-size:12px; margin:0; color:#ccc;">{row['recommendation']}</p>
        </div>
        """
        folium.CircleMarker(
            location=[row["lat"], row["lon"]],
            radius=18,
            color=row["risk_color"],
            fill=True,
            fill_color=row["risk_color"],
            fill_opacity=0.7,
            weight=3,
            popup=folium.Popup(popup_html, max_width=300),
            tooltip=f"{row['risk_emoji']} {row['tower_id']} — {row['predicted_temp_c']}°C ({row['risk_label']})",
        ).add_to(m)

        # Outer pulsing ring
        folium.CircleMarker(
            location=[row["lat"], row["lon"]],
            radius=26,
            color=row["risk_color"],
            fill=False,
            weight=1,
            opacity=0.4,
        ).add_to(m)

    # Legend
    legend_html = """
    <div style="position: fixed; bottom: 40px; left: 40px; z-index: 1000;
                background: rgba(10,14,26,0.92); border: 1px solid #00D4FF;
                border-radius: 10px; padding: 14px 20px; font-family: Arial;">
        <p style="margin:0 0 8px; color:#00D4FF; font-weight:bold; font-size:14px;">
            🌡️ Thermal Risk Legend
        </p>
        <p style="margin:3px 0; color:#22c55e;">🟢 Low Risk  — &lt; 30°C</p>
        <p style="margin:3px 0; color:#f59e0b;">🟡 Moderate  — 30–34°C</p>
        <p style="margin:3px 0; color:#ef4444;">🔴 Extreme   — ≥ 35°C</p>
    </div>
    """
    m.get_root().html.add_child(folium.Element(legend_html))

    return m
