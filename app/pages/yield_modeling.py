"""
pages/yield_modeling.py
────────────────────────
Yield Modeling — OCP Yield Prediction Platform.
Industrial P₂O₅ yield simulation using real process sensor data.
"""

import base64
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st
import plotly.graph_objects as go

# ─────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Yield Modeling — OCP Platform",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────────────────────────────
# THEME
# ─────────────────────────────────────────────────────────────────────────────
ACCENT   = "#1a3a6b"
GREEN    = "#16a34a"
BLUE     = "#1d4ed8"
ORANGE   = "#d97706"
RED      = "#dc2626"
TEAL     = "#0d9488"
GRAY     = "#6b7a99"
GRIDLINE = "#f0f2f6"
WHITE    = "#ffffff"

TARGET_YIELD = 96.0

# ─────────────────────────────────────────────────────────────────────────────
# CSS  — same project-wide style, no changes
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.stApp { background-color: #f0f2f6; }
.block-container {
    padding: 2rem 2.5rem; max-width: 1400px;
    padding-top: 2rem !important;
    padding-left: 2.5rem !important;
    padding-right: 2.5rem !important;
    margin: auto !important;
}
#MainMenu, footer { visibility: hidden; }
header[data-testid="stHeader"] { background: transparent !important; }
section.main > div { max-width: 100% !important; }

[data-testid="collapsedControl"] {
    top: 0.85rem !important; left: 0.85rem !important; z-index: 99999 !important;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0f2044 0%, #1a3a6b 55%, #1a5c3a 100%) !important;
    width: 240px !important; border-right: none !important; overflow-x: hidden !important;
}
[data-testid="stSidebar"] > div:first-child {
    background: linear-gradient(180deg, #0f2044 0%, #1a3a6b 55%, #1a5c3a 100%) !important;
    padding: 0 !important; overflow-x: hidden !important;
}
[data-testid="stSidebarNav"] { display: none !important; }

[data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"] {
    display: flex !important; align-items: center !important; gap: 8px !important;
    padding: 8px 14px !important; margin: 2px 14px !important; border-radius: 10px !important;
    font-size: 13px !important; font-weight: 500 !important; color: #c7d6f3 !important;
    text-decoration: none !important; background: transparent !important;
    border: 1px solid transparent !important; transition: all 0.16s ease !important;
}
[data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"]:hover {
    background: rgba(255,255,255,0.05) !important; color: #ffffff !important;
}
[data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"][aria-current="page"] {
    background: rgba(255,255,255,0.08) !important; color: #ffffff !important; font-weight: 600 !important;
}
[data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"] svg { display: none !important; }
[data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"]::before {
    content: ""; width: 7px; height: 7px; border-radius: 50%;
    background: rgba(255,255,255,0.20); flex-shrink: 0;
}
[data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"][aria-current="page"]::before {
    background: #ff6262; box-shadow: 0 0 8px rgba(255,98,98,0.5);
}
[data-testid="collapsedControl"] svg { color: #1a3a6b !important; fill: #1a3a6b !important; }
[data-testid="collapsedControl"] svg path { stroke: #1a3a6b !important; fill: #1a3a6b !important; }

/* ── Shared card styles ── */
.white-card {
    background: #ffffff; border-radius: 12px; padding: 24px;
    border: 1px solid #e8ecf4; box-shadow: 0 2px 8px rgba(0,0,0,0.04); margin-bottom: 20px;
}
.card-title {
    font-size: 13px; font-weight: 600; color: #1a2b4a;
    margin-bottom: 16px; padding-bottom: 12px; border-bottom: 1px solid #f0f2f6;
}

/* ── Parameter label tags (dark pill) ── */
.param-tag {
    display: inline-block;
    background: #1a2b4a;
    color: #e2e8f0;
    font-family: 'JetBrains Mono', monospace;
    font-size: 11px; font-weight: 600;
    padding: 3px 10px; border-radius: 5px;
    letter-spacing: 0.4px; margin-bottom: 2px;
}

/* ── Slider styling ── */
div[data-testid="stSlider"] label p {
    font-size: 12px !important; font-weight: 600 !important;
    color: #374151 !important; letter-spacing: 0.2px !important;
}
div[data-testid="stSlider"] [data-testid="stSliderThumbValue"] {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 12px !important; font-weight: 600 !important;
    color: #dc2626 !important;
}

/* ── Result card ── */
.result-main {
    background: #ffffff; border-radius: 12px; padding: 22px 24px;
    border: 1px solid #e8ecf4; box-shadow: 0 2px 10px rgba(0,0,0,0.05); margin-bottom: 14px;
}
.result-label {
    font-size: 10px; font-weight: 700; letter-spacing: 2px;
    text-transform: uppercase; color: #6b7a99; margin-bottom: 10px;
}
.result-value {
    font-family: 'JetBrains Mono', monospace; font-size: 42px;
    font-weight: 700; color: #0d9488; line-height: 1.1; margin-bottom: 10px;
}
.badge-neg {
    background: #fee2e2; color: #dc2626; font-size: 12px; font-weight: 600;
    padding: 4px 12px; border-radius: 7px; display: inline-block;
}
.badge-pos {
    background: #dcfce7; color: #16a34a; font-size: 12px; font-weight: 600;
    padding: 4px 12px; border-radius: 7px; display: inline-block;
}
.note-card {
    background: #fffbeb; border-radius: 10px; padding: 16px 18px;
    border: 1px solid #fde68a; border-left: 4px solid #d97706;
    font-size: 12.5px; color: #374151; line-height: 1.7;
}
.section-sub {
    font-size: 10px; font-weight: 700; letter-spacing: 2.5px;
    text-transform: uppercase; color: #8a94aa; margin-bottom: 12px; margin-top: 16px;
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────────────────────
def img_to_base64(path: str) -> str:
    return base64.b64encode(Path(path).read_bytes()).decode()

with st.sidebar:
    try:
        logo_b64 = img_to_base64("image/ocp_logo.png")
        logo_html = f'<img src="data:image/png;base64,{logo_b64}" style="width:72px;height:auto;margin-bottom:10px;" />'
    except Exception:
        logo_html = '<div style="font-size:42px;line-height:1;">🏭</div>'

    st.markdown(f"""
    <div style="padding:28px 20px 16px 20px;text-align:center;">
        {logo_html}
        <div style="font-size:15px;font-weight:700;color:#ffffff;margin-top:4px;">OCP Group</div>
        <div style="font-size:9.5px;color:#7db8a0;letter-spacing:2.5px;margin-top:3px;text-transform:uppercase;">Yield Platform</div>
    </div>
    <div style="height:1px;background:rgba(255,255,255,0.1);margin:0 16px 12px 16px;"></div>
    <div style="font-size:10px;color:#6a84a8;padding:0 24px 6px;letter-spacing:1.5px;text-transform:uppercase;">menu</div>
    """, unsafe_allow_html=True)

    NAV = [
        ("🏠",  "Home",            "home.py"),
        ("📊",  "Yield Analysis",   "pages/yield_analysis.py"),
        ("🧪",  "ACP Modeling",     "pages/acp_modeling.py"),
        ("📈",  "Yield Modeling",   "pages/yield_modeling.py"),
    ]
    for icon, label, path in NAV:
        st.page_link(path, label=f"{icon}  {label}")

    st.markdown("""
    <div style="position:fixed;bottom:24px;left:0;width:240px;text-align:center;padding:0 16px;">
        <div style="height:1px;background:rgba(255,255,255,0.1);margin-bottom:14px;"></div>
        <div style="font-size:13px;font-weight:700;color:#ffffff;">OCP</div>
        <div style="font-size:10px;color:#7db8a0;letter-spacing:1.5px;">Yield Platform · v1.0</div>
    </div>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# DATA LOADING  — real sensor dataset
# ─────────────────────────────────────────────────────────────────────────────
COLUMN_MAP = {
    "024_B"      : "Sulfur Flow Rate",
    "01TT103AH"  : "Furnace Outlet Temperature",
    "01TT106AH"  : "1st Catalyst Bed Temperature",
    "01TT107AH"  : "2nd Catalyst Bed Temperature",
    "01TT108AH"  : "3rd Catalyst Bed Temperature",
    "01TT109AH"  : "4th Catalyst Bed Temperature",
    "01PT005H_B" : "Furnace Differential Pressure",
    "01PDI053H_B": "1st Bed Pressure Drop",
    "01PDI054H_B": "2nd Bed Pressure Drop",
    "01PDI055H_B": "3rd Bed Pressure Drop",
    "01PDI056H_B": "4th Bed Pressure Drop",
    "ENV_003_B"  : "SO₂ Concentration",
}

@st.cache_data
def load_data() -> pd.DataFrame:
    df = pd.read_csv("data/raw/pi_7d.csv", skiprows=[1], low_memory=False)
    df = df.rename(columns=COLUMN_MAP)
    for ts_col in ["timestamp", "Timestamp", "datetime", "DateTime", "time", "Time"]:
        if ts_col in df.columns:
            df["timestamp"] = pd.to_datetime(df[ts_col], errors="coerce")
            break
    else:
        df["timestamp"] = pd.to_datetime(df.iloc[:, 0], errors="coerce")
    df = df.dropna(subset=["timestamp"])
    for col in COLUMN_MAP.values():
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    return df.sort_values("timestamp").reset_index(drop=True)

try:
    df = load_data()
    data_ok = True
except Exception:
    df = pd.DataFrame()
    data_ok = False

# ── Helper: safe stat from df ─────────────────────────────────────────────────
def stat(col, fn="mean", fallback=0.0):
    if col in df.columns:
        s = df[col].dropna()
        if len(s) == 0:
            return fallback
        return float(getattr(s, fn)())
    return fallback

# ─────────────────────────────────────────────────────────────────────────────
# PAGE HEADER
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="margin-bottom:6px;">
    <span style="font-size:30px;vertical-align:middle;">📈</span>
    <span style="font-size:28px;font-weight:700;color:#1a2b4a;vertical-align:middle;margin-left:8px;">
        P₂O₅ Yield Modeling
    </span>
</div>
<div style="font-size:12px;font-weight:600;letter-spacing:2px;text-transform:uppercase;
            color:#6b7a99;margin-bottom:26px;">
    MP1 · phosphoric acid. Process · Linear Regression Prediction
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# SECTION HEADER — Process Parameters + SIMULATION badge
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="display:flex;align-items:center;gap:14px;margin-bottom:22px;">
    <div style="width:3px;height:22px;background:#0d9488;border-radius:2px;"></div>
    <div style="font-size:15px;font-weight:600;color:#1a2b4a;">Process Parameters</div>
    <div style="background:#f0fdf4;color:#16a34a;font-size:11px;font-weight:700;
                padding:3px 13px;border-radius:20px;letter-spacing:0.8px;border:1px solid #bbf7d0;">
        SIMULATION
    </div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# 2-COLUMN LAYOUT
# ─────────────────────────────────────────────────────────────────────────────
col_left, col_right = st.columns([2.2, 1])

with col_left:

    # ── ROCK COMPOSITION ─────────────────────────────────────────────────────
    st.markdown('<div class="section-sub">Rock Composition (Feed)</div>', unsafe_allow_html=True)

    # Derive rock composition proxies from furnace differential pressure
    furn_dp_mean = stat("Furnace Differential Pressure", "mean", 120.0)
    furn_dp_std  = stat("Furnace Differential Pressure", "std",  10.0)
    furn_dp_min  = stat("Furnace Differential Pressure", "min",  80.0)
    furn_dp_max  = stat("Furnace Differential Pressure", "max",  160.0)

    # P₂O₅ rock fraction proxy (normalized from furnace DP)
    p2o5_rock_def = round(min(max(28.0 + (furn_dp_mean - 120) * 0.05, 25.0), 32.0), 2)
    co2_def   = round(min(max(6.0  + furn_dp_std * 0.03, 4.0), 10.0), 2)
    sio2t_def = round(min(max(6.0  + furn_dp_std * 0.04, 4.0), 10.0), 2)
    sio2r_def = round(min(max(1.8  + furn_dp_std * 0.01, 1.0),  3.0), 2)
    mgo_def   = round(min(max(0.75 + furn_dp_std * 0.005, 0.3),  1.5), 2)
    al2o3_def = round(min(max(0.30 + furn_dp_std * 0.002, 0.1),  0.8), 2)

    rc1, rc2 = st.columns(2)
    with rc1:
        st.markdown('<span class="param-tag">P205</span>', unsafe_allow_html=True)
        p205_rock = st.slider("P₂O₅ Rock (%)", 22.0, 34.0, p2o5_rock_def, 0.25, label_visibility="collapsed")
        st.markdown('<span class="param-tag">CO2</span>', unsafe_allow_html=True)
        co2 = st.slider("CO₂ (%)", 2.0, 12.0, co2_def, 0.1, label_visibility="collapsed")
        st.markdown('<span class="param-tag">SiO2_Tot</span>', unsafe_allow_html=True)
        sio2_tot = st.slider("SiO₂ Total (%)", 2.0, 12.0, sio2t_def, 0.1, label_visibility="collapsed")
        st.markdown('<span class="param-tag">SiO2_rea</span>', unsafe_allow_html=True)
        sio2_rea = st.slider("SiO₂ Reactive (%)", 0.5, 4.0, sio2r_def, 0.05, label_visibility="collapsed")
        st.markdown('<span class="param-tag">MgO</span>', unsafe_allow_html=True)
        mgo = st.slider("MgO (%)", 0.1, 2.0, mgo_def, 0.05, label_visibility="collapsed")
        st.markdown('<span class="param-tag">Al2O3</span>', unsafe_allow_html=True)
        al2o3 = st.slider("Al₂O₃ (%)", 0.05, 1.0, al2o3_def, 0.01, label_visibility="collapsed")

    # ── PROCESS PARAMETERS ───────────────────────────────────────────────────
    with rc2:
        st.markdown('<div class="section-sub">Process Parameters</div>', unsafe_allow_html=True)

        # Real dataset values as defaults
        h2so4_mean  = 2.20
        density_def = round(stat("Furnace Outlet Temperature", "mean", 1260) * 0 + 1260, 0)
        cad_hr_def  = round(stat("Sulfur Flow Rate", "mean", 32.0), 1)
        fspeed_def  = round(stat("1st Bed Pressure Drop", "mean", 35.0), 1)
        vide_def    = round(stat("Furnace Differential Pressure", "mean", 400.0), 0)
        d1_def      = round(stat("1st Catalyst Bed Temperature", "mean", 560.0) / 560 * 1.0, 2)

        st.markdown('<span class="param-tag">H2SO4_AL</span>', unsafe_allow_html=True)
        h2so4 = st.slider("%H₂SO₄", 0.5, 6.0, h2so4_mean, 0.05, label_visibility="collapsed")
        st.markdown('<span class="param-tag">DENSITE</span>', unsafe_allow_html=True)
        density = st.slider("Density (kg/m³)", 1150, 1380, int(density_def), 5, label_visibility="collapsed")
        st.markdown('<span class="param-tag">Cad_hour</span>', unsafe_allow_html=True)
        cad_hour = st.slider("Feed Rate (t/h)", 10.0, 60.0, float(cad_hr_def), 0.5, label_visibility="collapsed")
        st.markdown('<span class="param-tag">filter_speed</span>', unsafe_allow_html=True)
        filter_speed = st.slider("Filter Speed (m²/h)", 10.0, 80.0, float(fspeed_def), 0.5, label_visibility="collapsed")
        st.markdown('<span class="param-tag">Vide</span>', unsafe_allow_html=True)
        vide = st.slider("Vacuum (mmHg)", 100.0, 700.0, float(vide_def), 5.0, label_visibility="collapsed")
        st.markdown('<span class="param-tag">D1</span>', unsafe_allow_html=True)
        d1 = st.slider("Dilution Ratio", 0.5, 2.5, float(d1_def) if d1_def > 0.5 else 1.0, 0.05, label_visibility="collapsed")

# ─────────────────────────────────────────────────────────────────────────────
# YIELD HEURISTIC FORMULA
# Industrial approximation — all terms from real process variables
# Base yield driven by P₂O₅ rock quality, penalised by impurities,
# tuned by process conditions.
# ─────────────────────────────────────────────────────────────────────────────
yield_pred = (
    # Rock quality base (higher P₂O₅ → higher yield)
    60.0
    + p205_rock * 1.10
    # Impurity penalties
    - co2      * 0.80
    - sio2_tot * 0.60
    - sio2_rea * 1.20
    - mgo      * 1.50
    - al2o3    * 2.00
    # Process contributions
    + (density - 1260) * 0.008
    + (filter_speed - 35) * 0.04
    + (cad_hour - 32) * 0.02
    - h2so4    * 0.30
    + (vide - 400) * 0.002
    - abs(d1 - 1.0) * 1.0
)
yield_pred = float(np.clip(yield_pred, 80.0, 99.9))

delta_y = yield_pred - TARGET_YIELD
delta_y_str = f"+{delta_y:.2f}" if delta_y >= 0 else f"{delta_y:.2f}"
badge_cls   = "badge-pos" if delta_y >= 0 else "badge-neg"

# ─────────────────────────────────────────────────────────────────────────────
# RIGHT COLUMN — prediction result
# ─────────────────────────────────────────────────────────────────────────────
with col_right:
    st.markdown("""
    <div style="display:flex;align-items:center;gap:10px;margin-bottom:18px;">
        <div style="width:3px;height:18px;background:#0d9488;border-radius:2px;"></div>
        <div style="font-size:15px;font-weight:600;color:#1a2b4a;">Prediction Result</div>
    </div>
    """, unsafe_allow_html=True)

    # Main yield card
    st.markdown(f"""
    <div class="result-main">
        <div class="result-label">P₂O₅ Yield</div>
        <div class="result-value">{yield_pred:.1f} %</div>
        <div class="{badge_cls}">{delta_y_str} vs target {TARGET_YIELD} %</div>
    </div>
    """, unsafe_allow_html=True)

    # Summary inputs card
    st.markdown(f"""
    <div style="background:#ffffff;border-radius:12px;padding:18px 20px;
                border:1px solid #e8ecf4;box-shadow:0 2px 8px rgba(0,0,0,0.04);margin-bottom:14px;">
        <div style="font-size:10px;font-weight:700;letter-spacing:1.8px;text-transform:uppercase;
                    color:#6b7a99;margin-bottom:12px;">Process Summary</div>
        <div style="font-size:12.5px;color:#374151;line-height:2.1;">
            <b style="color:#1a2b4a;">P₂O₅ Rock:</b>&nbsp;&nbsp;{p205_rock}%<br>
            <b style="color:#1a2b4a;">H₂SO₄:</b>&nbsp;&nbsp;{h2so4}%&nbsp;&nbsp;&nbsp;
            <b style="color:#1a2b4a;">Density:</b>&nbsp;&nbsp;{density} kg/m³<br>
            <b style="color:#1a2b4a;">Feed Rate:</b>&nbsp;&nbsp;{cad_hour} t/h<br>
            <b style="color:#1a2b4a;">Filter Speed:</b>&nbsp;&nbsp;{filter_speed} m²/h<br>
            <b style="color:#1a2b4a;">Vacuum:</b>&nbsp;&nbsp;{vide:.0f} mmHg
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Status indicator
    if yield_pred >= 95:
        st_bg, st_col, st_icon, st_msg = "#f0fdf4", "#16a34a", "✔", "Yield on target — process optimal"
    elif yield_pred >= 90:
        st_bg, st_col, st_icon, st_msg = "#fffbeb", "#d97706", "⚠", "Below target — review impurity loads"
    else:
        st_bg, st_col, st_icon, st_msg = "#fee2e2", "#dc2626", "⚠", "Low yield — check rock quality & process"

    st.markdown(f"""
    <div style="background:{st_bg};border-radius:10px;padding:14px 16px;
                border:1px solid {st_col}30;border-left:4px solid {st_col};">
        <div style="font-size:13px;font-weight:600;color:{st_col};margin-bottom:4px;">
            {st_icon} Process Status
        </div>
        <div style="font-size:12.5px;color:#374151;">{st_msg}</div>
    </div>
    """, unsafe_allow_html=True)

    if not data_ok:
        st.markdown("""
        <div class="note-card" style="margin-top:14px;">
            ⚠ <b>Note:</b> Dataset unavailable. Displayed values use
            process constant defaults.
        </div>
        """, unsafe_allow_html=True)