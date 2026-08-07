"""
simulator.py — TowerCool AI Simulator & Calculator Logic
Handles:
  - Smart Traffic Load-Shifting Simulator
  - OPEX & Carbon Savings Calculator
"""

import math


# ── Constants ───────────────────────────────────────────────────────────────
# Temperature reduction per % of load shifted (empirically derived)
TEMP_REDUCTION_PER_PCT = 0.04        # °C per 1% load shifted
MAX_LOAD_SHIFT_PCT     = 30          # Cap at 30% to stay within radio capacity

# Electricity & carbon
DEFAULT_RATE_RM        = 0.571       # RM/kWh — TNB C2 commercial tariff (2024)
KG_CO2_PER_KWH        = 0.585       # Malaysia grid emission factor (kg CO2e/kWh)
HVAC_FRACTION          = 0.50        # HVAC as fraction of total site power
DEFAULT_SITE_KW        = 8.5         # Typical BTS site power draw (kW)

# Risk thresholds (mirrors map_utils — duplicated here to avoid circular imports)
RISK_LOW_MAX  = 30.0
RISK_MOD_MAX  = 34.0


def _get_risk_level(temp: float) -> tuple:
    """Local copy of get_risk_level to avoid circular imports."""
    if temp < RISK_LOW_MAX:
        return "Low Risk", "#22c55e", "🟢"
    elif temp < RISK_MOD_MAX:
        return "Moderate Risk", "#f59e0b", "🟡"
    else:
        return "Extreme Risk", "#ef4444", "🔴"


# ── Traffic Load-Shift Simulator ─────────────────────────────────────────────

def simulate_load_shift(current_temp_c: float, load_shift_pct: int) -> dict:
    """
    Simulates shifting X% of traffic load to adjacent cooler towers.

    Args:
        current_temp_c : Current predicted internal shelter temperature (°C)
        load_shift_pct : Percentage of load to shift (0–30%)

    Returns:
        dict with new_temp, temp_drop, new_risk_level, and narrative
    """
    load_shift_pct = min(load_shift_pct, MAX_LOAD_SHIFT_PCT)
    temp_drop      = round(load_shift_pct * TEMP_REDUCTION_PER_PCT, 2)
    new_temp       = round(current_temp_c - temp_drop, 2)
    old_risk, _, _ = _get_risk_level(current_temp_c)
    new_risk, new_color, new_emoji = _get_risk_level(new_temp)

    return {
        "original_temp_c": current_temp_c,
        "load_shift_pct":  load_shift_pct,
        "temp_drop_c":     temp_drop,
        "new_temp_c":      new_temp,
        "old_risk":        old_risk,
        "new_risk":        new_risk,
        "new_risk_color":  new_color,
        "new_risk_emoji":  new_emoji,
    }


# ── OPEX & Carbon Savings Calculator ─────────────────────────────────────────

def calculate_savings(
    num_towers: int,
    site_power_kw: float   = DEFAULT_SITE_KW,
    savings_pct: float     = 0.20,            # default 20% HVAC reduction
    rate_rm_per_kwh: float = DEFAULT_RATE_RM,
    hours_per_month: int   = 720,
) -> dict:
    """
    Calculates monthly OPEX and CO2 savings from TowerCool AI pre-cooling.

    Args:
        num_towers        : Number of cell sites
        site_power_kw     : Total site power draw (kW)
        savings_pct       : Expected HVAC energy reduction (fraction, 0–1)
        rate_rm_per_kwh   : Electricity tariff (RM/kWh)
        hours_per_month   : Operating hours per month (default 720 = 24×30)

    Returns:
        dict with kWh_saved, rm_saved, usd_saved, co2_kg_saved per month
    """
    hvac_kw_per_site     = site_power_kw * HVAC_FRACTION
    hvac_kwh_per_site    = hvac_kw_per_site * hours_per_month
    saved_kwh_per_site   = hvac_kwh_per_site * savings_pct
    total_kwh_saved      = saved_kwh_per_site * num_towers

    total_rm_saved       = total_kwh_saved * rate_rm_per_kwh
    total_usd_saved      = total_rm_saved / 4.47          # approximate MYR→USD
    total_co2_kg_saved   = total_kwh_saved * KG_CO2_PER_KWH
    total_co2_ton_saved  = total_co2_kg_saved / 1000

    # Annualized
    annual_rm_saved      = total_rm_saved * 12
    annual_co2_ton_saved = total_co2_ton_saved * 12

    return {
        "num_towers":          num_towers,
        "site_power_kw":       site_power_kw,
        "savings_pct":         savings_pct,
        "hvac_kwh_per_site":   round(hvac_kwh_per_site, 1),
        "saved_kwh_total":     round(total_kwh_saved, 1),
        "rm_saved_monthly":    round(total_rm_saved, 2),
        "usd_saved_monthly":   round(total_usd_saved, 2),
        "co2_kg_saved_monthly":round(total_co2_kg_saved, 1),
        "co2_ton_saved_monthly":round(total_co2_ton_saved, 3),
        "annual_rm_saved":     round(annual_rm_saved, 2),
        "annual_co2_ton_saved":round(annual_co2_ton_saved, 2),
    }
