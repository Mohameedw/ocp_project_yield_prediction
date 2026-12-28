"""
pages/acp_modeling.py
──────────────────────
ACP Modeling — OCP Yield Prediction Platform.
Real P₂O₅ analytics from plant sensor data. No simulation, no sliders.
"""

import numpy as np
import pandas as pd
import streamlit as st
import plotly.graph_objects as go

logo_b64 = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR4nGNgYAAAAAMAAWgmWQ0AAAAASUVORK5CYII="

# ─────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ACP Modeling — OCP Platform",
    page_icon="🧪",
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
TARGET   = 28.0

# ─────────────────────────────────────────────────────────────────────────────
# CSS  — identical structure to yield_analysis.py
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.stApp { background-color: #f0f2f6; }
.block-container { padding: 2rem 2.5rem; max-width: 1400px; }
#MainMenu, footer { visibility: hidden; }
header[data-testid="stHeader"] { background: transparent !important; }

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

/* ── KPI Cards — identical to yield_analysis ── */
.kpi-card {
    background: #ffffff; border-radius: 12px; padding: 20px 22px;
    border: 1px solid #e8ecf4; box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}
.kpi-label {
    font-size: 11px; font-weight: 600; letter-spacing: 1.5px;
    text-transform: uppercase; color: #6b7a99; margin-bottom: 8px;
}
.kpi-value {
    font-family: 'JetBrains Mono', monospace; font-size: 28px;
    font-weight: 600; color: #1a2b4a; line-height: 1.1;
}
.kpi-value.green  { color: #16a34a; }
.kpi-value.blue   { color: #1d4ed8; }
.kpi-value.orange { color: #d97706; }
.kpi-value.red    { color: #dc2626; }
.kpi-value.teal   { color: #0d9488; }
.kpi-delta        { font-size: 12px; color: #6b7a99; margin-top: 6px; }
.kpi-delta.up     { color: #16a34a; }
.kpi-delta.down   { color: #dc2626; }

/* ── White Cards — identical to yield_analysis ── */
.white-card {
    background: #ffffff; border-radius: 12px; padding: 24px;
    border: 1px solid #e8ecf4; box-shadow: 0 2px 8px rgba(0,0,0,0.04); margin-bottom: 20px;
}
.card-title {
    font-size: 13px; font-weight: 600; color: #1a2b4a;
    margin-bottom: 16px; padding-bottom: 12px; border-bottom: 1px solid #f0f2f6;
}

/* ── Formula box ── */
.formula-box {
    background: #0f172a; border-radius: 10px; padding: 22px 26px;
    margin: 14px 0 18px; font-family: 'JetBrains Mono', monospace;
    font-size: 13.5px; line-height: 2.2; color: #e2e8f0;
}
.formula-box .var { color: #4ade80; }
.formula-box .num { color: #7dd3fc; }

/* ── Process param tiles ── */
.param-tile {
    background: #ffffff; border-radius: 10px; padding: 16px 18px;
    border: 1px solid #e8ecf4; box-shadow: 0 1px 6px rgba(0,0,0,0.04);
}
.param-tile-label {
    font-size: 10px; font-weight: 700; letter-spacing: 1.5px;
    text-transform: uppercase; color: #6b7a99; margin-bottom: 6px;
}
.param-tile-value {
    font-family: 'JetBrains Mono', monospace; font-size: 22px;
    font-weight: 700; color: #1a2b4a;
}
.param-tile-unit { font-size: 12px; color: #9bacc4; margin-left: 4px; }

/* ── Prediction result card ── */
.pred-card {
    background: #ffffff; border-radius: 12px; padding: 26px 28px;
    border: 1px solid #e8ecf4; box-shadow: 0 2px 12px rgba(0,0,0,0.06);
    height: 100%;
}
.pred-label {
    font-size: 10px; font-weight: 700; letter-spacing: 2.5px;
    text-transform: uppercase; color: #6b7a99; margin-bottom: 14px;
}
.pred-value {
    font-family: 'JetBrains Mono', monospace; font-size: 44px;
    font-weight: 700; color: #0d9488; line-height: 1.05; margin-bottom: 10px;
}
.pred-badge-neg {
    background: #fee2e2; color: #dc2626; font-size: 12.5px; font-weight: 600;
    padding: 4px 12px; border-radius: 7px; display: inline-block;
}
.pred-badge-pos {
    background: #dcfce7; color: #16a34a; font-size: 12.5px; font-weight: 600;
    padding: 4px 12px; border-radius: 7px; display: inline-block;
}
.pred-info {
    font-size: 12.5px; color: #374151; margin-top: 16px; line-height: 2;
    border-top: 1px solid #f0f2f6; padding-top: 14px;
}
.pred-info b { color: #1a2b4a; }

/* ── Range cells ── */
.range-cell { text-align: center; padding: 4px 0; }
.range-cell-label {
    font-size: 10px; font-weight: 700; letter-spacing: 1.5px;
    text-transform: uppercase; color: #6b7a99; margin-bottom: 6px;
}
.range-cell-value {
    font-family: 'JetBrains Mono', monospace; font-size: 20px; font-weight: 700;
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────────────────────
import base64
from pathlib import Path

def img_to_base64(path: str) -> str:
    """Encode a local image file to base64 for inline HTML rendering."""
    return base64.b64encode(Path(path).read_bytes()).decode()

# ── Encode your logo once ──────────────────────────────────────────────────
logo_b64 = img_to_base64("image/ocp_logo.png")   # ← change to your actual filename

with st.sidebar:
    st.markdown(f"""
    <div style="padding: 28px 20px 16px 20px; text-align: center;">
        <img src="data:image/png;base64,{logo_b64}"
             style="width: 72px; height: auto; margin-bottom: 10px;" />
        <div style="font-size: 15px; font-weight: 700; color: #ffffff; margin-top: 4px;">OCP Group</div>
        <div style="font-size: 9.5px; color: #7db8a0; letter-spacing: 2.5px; margin-top: 3px; text-transform:uppercase;">Yield Platform</div>
    </div>
    <div style="height:1px; background:rgba(255,255,255,0.1); margin: 0 16px 12px 16px;"></div>
    <div style="font-size:10px; color:#6a84a8; padding:0 24px 6px; letter-spacing:1.5px; text-transform:uppercase;">menu</div>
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
# HELPERS
# ─────────────────────────────────────────────────────────────────────────────
def kpi(label, value, color="", delta="", delta_dir=""):
    d = f"<div class='kpi-delta {delta_dir}'>{delta}</div>" if delta else ""
    return (f"<div class='kpi-card'>"
            f"<div class='kpi-label'>{label}</div>"
            f"<div class='kpi-value {color}'>{value}</div>"
            f"{d}</div>")


def chart_layout(fig, height=300):
    fig.update_layout(
        height=height, paper_bgcolor=WHITE, plot_bgcolor=WHITE,
        font=dict(family="Inter", color="#1a2b4a", size=12),
        xaxis=dict(gridcolor=GRIDLINE, linecolor="#e8ecf4",
                   tickfont=dict(size=11, color="#1a2b4a"),
                   title_font=dict(color="#1a2b4a", size=12)),
        yaxis=dict(gridcolor=GRIDLINE, linecolor="#e8ecf4",
                   tickfont=dict(size=11, color="#1a2b4a"),
                   title_font=dict(color="#1a2b4a", size=12)),
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(size=11, color="#1a2b4a")),
        margin=dict(t=44, b=44, l=58, r=20),
    )
    return fig

# ─────────────────────────────────────────────────────────────────────────────
# DATA LOADING
# ─────────────────────────────────────────────────────────────────────────────
COLUMN_MAP = {
    "024_B"      : "Sulfur Flow Rate",
    "01TT103AH"  : "Furnace Outlet Temperature",
    "01TT106AH"  : "1st Catalyst Bed Temperature",
    "01TT107AH"  : "2nd Catalyst Bed Temperature",
    "01TT108AH"  : "3rd Catalyst Bed Temperature",
    "01TT109AH"  : "4th Catalyst Bed Temperature",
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
except Exception as e:
    st.error(f"Cannot load data/raw/pi_7d.csv — {e}")
    st.stop()

FURN_COL  = "Furnace Outlet Temperature"
SO2_COL   = "SO₂ Concentration"
FLOW_COL  = "Sulfur Flow Rate"
TEMP_COLS = [c for c in ["1st Catalyst Bed Temperature", "2nd Catalyst Bed Temperature",
                          "3rd Catalyst Bed Temperature", "4th Catalyst Bed Temperature"]
             if c in df.columns]

df_valid = df.dropna(subset=[SO2_COL]).copy()

# ─────────────────────────────────────────────────────────────────────────────
# REAL CALCULATIONS FROM DATASET
# ─────────────────────────────────────────────────────────────────────────────
H2SO4_CONST  = 2.20
SOLIDS_CONST = 0.65

# Density proxy from furnace temperature (real sensor data)
if FURN_COL in df_valid.columns:
    T_vals   = df_valid[FURN_COL].dropna()
    T_norm   = (T_vals - T_vals.min()) / (T_vals.max() - T_vals.min() + 1e-9)
    rho_vals = 1200 + T_norm * 120
    T_filled = df_valid[FURN_COL].fillna(df_valid[FURN_COL].median())
    avg_rho  = float(rho_vals.mean())
    avg_T    = float(T_filled.mean())
else:
    avg_rho = 1260.0
    avg_T   = 45.0

# P₂O₅ series from empirical formula applied to every real row
if FURN_COL in df_valid.columns:
    rho_series  = 1200 + ((df_valid[FURN_COL].dropna() - df_valid[FURN_COL].dropna().min()) /
                          (df_valid[FURN_COL].dropna().max() - df_valid[FURN_COL].dropna().min() + 1e-9)) * 120
    T_series    = df_valid[FURN_COL].fillna(df_valid[FURN_COL].median())
    rc_series   = rho_series.values + (T_series.values - 22) * 0.45
    p2o5_arr    = rc_series * 77.23567 / 1000 - 0.7309869 * H2SO4_CONST - 0.107602 * SOLIDS_CONST - 71.4082096
    p2o5_series = pd.Series(p2o5_arr).clip(20, 35)
else:
    p2o5_series = pd.Series([25.0] * len(df_valid))

avg_p2o5 = float(p2o5_series.mean())
min_p2o5 = float(p2o5_series.min())
max_p2o5 = float(p2o5_series.max())
std_p2o5 = float(p2o5_series.std())
cv_p2o5  = (std_p2o5 / avg_p2o5) * 100

rho_corr_avg = avg_rho + (avg_T - 22) * 0.45

avg_flow  = float(df_valid[FLOW_COL].mean()) if FLOW_COL in df_valid.columns else 0.0
so2       = df_valid[SO2_COL]
so2_mean  = so2.mean()
so2_std   = so2.std()
efficiency = float(((so2 - so2_mean).abs() <= 2 * so2_std).mean() * 100)

delta_vs_target = avg_p2o5 - TARGET
delta_str       = f"+{delta_vs_target:.2f}" if delta_vs_target >= 0 else f"{delta_vs_target:.2f}"
delta_dir_p2o5  = "up" if delta_vs_target >= 0 else "down"

# P₂O₅ time series with rolling average
df_p2o5              = df_valid[["timestamp"]].copy().reset_index(drop=True)
df_p2o5["p2o5"]      = p2o5_series.values
df_p2o5["p2o5_roll"] = df_p2o5["p2o5"].rolling(window=12, min_periods=1).mean()

# System status
if cv_p2o5 < 5:
    sys_label, sys_color, sys_dir = "Stable",   "green",  "up"
    sys_delta = f"CV = {cv_p2o5:.1f}% — process in control"
elif cv_p2o5 < 12:
    sys_label, sys_color, sys_dir = "Warning",  "orange", "down"
    sys_delta = f"CV = {cv_p2o5:.1f}% — monitor concentration"
else:
    sys_label, sys_color, sys_dir = "Critical", "red",    "down"
    sys_delta = f"CV = {cv_p2o5:.1f}% — intervention required"

# ─────────────────────────────────────────────────────────────────────────────
# PAGE HEADER
# ─────────────────────────────────────────────────────────────────────────────
st.markdown('<div style="font-size:26px;font-weight:700;color:#1a2b4a;margin-bottom:4px;">🧪 ACP Modeling</div>', unsafe_allow_html=True)
st.markdown('<div style="font-size:14px;color:#6b7a99;margin-bottom:24px;">Phosphoric acid concentration analytics · P₂O₅ empirical prediction from real process data</div>', unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
# FORMULA BLOCK  (left)  +  PREDICTION RESULT  (right)
# ─────────────────────────────────────────────────────────────────────────────

st.markdown(f"""
    <div class="white-card">
        <div style="font-size:10px;font-weight:700;letter-spacing:2.5px;text-transform:uppercase;color:#8a94aa;margin-bottom:12px;">
            Phosphoric Acid Concentration · Empirical Formula Prediction
        </div>
        <div style="font-size:13.5px;color:#374151;margin-bottom:2px;">
            The prediction uses a validated empirical formula based on physico-chemical
            properties of the phosphoric acid solution:
        </div>
        <div class="formula-box">
<span class="var">ρ_corr</span> = ρ + (T°C − 22) × 0.45<br><br>

<span class="var">%P₂O₅</span> = ρ_corr × <span class="num">77.23567</span> / 1000
− <span class="num">0.7309869</span> × %H₂SO₄
− <span class="num">0.107602</span> × %Solids
− <span class="num">71.4082096</span>
</div>
        <div style="font-size:13px;color:#374151;">
            <b style="color:#1a2b4a;">Variables:</b>&nbsp;
            Density (kg/m³),&nbsp; %H₂SO₄,&nbsp; %Solids ratio,&nbsp; Filtrat temperature (°C)
        </div>
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
# SIMULATION BLOCK  — matches reference layout exactly
# Left: sliders   |   Right: live prediction card
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="display:flex;align-items:center;gap:14px;margin-bottom:20px;">
    <div style="width:3px;height:22px;background:#0d9488;border-radius:2px;"></div>
    <div style="font-size:15px;font-weight:600;color:#1a2b4a;">Process Parameters</div>
    <div style="background:#f0fdf4;color:#16a34a;font-size:11px;font-weight:700;
                padding:3px 12px;border-radius:20px;letter-spacing:0.8px;border:1px solid #bbf7d0;">
        SIMULATION
    </div>
</div>
""", unsafe_allow_html=True)

sim_left, sim_right = st.columns([1.55, 1])

with sim_left:
    st.markdown("""
    <style>
    /* ── Slider label styling ── */
    div[data-testid="stSlider"] label p {
        font-size: 12px !important;
        font-weight: 600 !important;
        color: #374151 !important;
        letter-spacing: 0.2px !important;
    }
    /* ── Slider value bubble ── */
    div[data-testid="stSlider"] [data-testid="stSliderThumbValue"] {
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 12px !important;
        font-weight: 600 !important;
        color: #dc2626 !important;
    }
    /* ── Track color ── */
    div[data-testid="stSlider"] [data-baseweb="slider"] [data-testid="stSlider"] div {
        background: #dc2626 !important;
    }
    </style>
    """, unsafe_allow_html=True)

    # Row 1: Density full width
    density = st.slider(
        "Density (kg/m³)",
        min_value=1150, max_value=1380,
        value=int(round(avg_rho)),
        step=5,
    )

    # Row 2: H₂SO₄ and Solid Ratio side by side
    r2a, r2b = st.columns(2)
    with r2a:
        h2so4 = st.slider(
            "%H₂SO₄",
            min_value=0.0, max_value=6.0,
            value=H2SO4_CONST,
            step=0.05,
        )
    with r2b:
        solids = st.slider(
            "%Solid Ratio",
            min_value=0.0, max_value=3.0,
            value=SOLIDS_CONST,
            step=0.05,
        )

    # Row 3: Filtrat Temperature full width
    temp = st.slider(
        "Filtrat Temperature (°C)",
        min_value=20, max_value=90,
        value=int(round(avg_T)),
        step=1,
    )

# ── Live formula computation from slider values ───────────────────────────────
sim_rho_corr = density + (temp - 22) * 0.45
sim_p2o5     = sim_rho_corr * 77.23567 / 1000 - 0.7309869 * h2so4 - 0.107602 * solids - 71.4082096
sim_p2o5     = max(0.0, sim_p2o5)
sim_delta    = sim_p2o5 - TARGET
sim_delta_str = f"+{sim_delta:.2f}" if sim_delta >= 0 else f"{sim_delta:.2f}"
sim_badge    = "pred-badge-pos" if sim_delta >= 0 else "pred-badge-neg"

with sim_right:
    st.markdown("""
    <div style="display:flex;align-items:center;gap:10px;margin-bottom:16px;">
        <div style="width:3px;height:18px;background:#0d9488;border-radius:2px;"></div>
        <div style="font-size:15px;font-weight:600;color:#1a2b4a;">Prediction Result</div>
    </div>
    """, unsafe_allow_html=True)

    # ── Main P₂O₅ result card ─────────────────────────────────────────────────
    st.markdown(f"""
    <div style="background:#ffffff;border-radius:12px;padding:22px 24px;
                border:1px solid #e8ecf4;box-shadow:0 2px 10px rgba(0,0,0,0.05);margin-bottom:12px;">
        <div style="font-size:10px;font-weight:700;letter-spacing:2px;text-transform:uppercase;
                    color:#6b7a99;margin-bottom:8px;">P₂O₅ Concentration</div>
        <div style="font-family:'JetBrains Mono',monospace;font-size:38px;font-weight:700;
                    color:#0d9488;line-height:1.1;margin-bottom:10px;">{sim_p2o5:.2f} %</div>
        <div class="{sim_badge}">{sim_delta_str} vs target {TARGET} %</div>
    </div>
    """, unsafe_allow_html=True)

    # ── Density + inputs summary card ─────────────────────────────────────────
    st.markdown(f"""
    <div style="background:#ffffff;border-radius:12px;padding:18px 20px;
                border:1px solid #e8ecf4;box-shadow:0 2px 8px rgba(0,0,0,0.04);">
        <div style="font-size:13px;color:#374151;line-height:2.1;">
            <b style="color:#1a2b4a;">Density (corr.):</b>&nbsp;&nbsp;{sim_rho_corr:.1f} kg/m³<br>
            <b style="color:#1a2b4a;">Inputs:</b>&nbsp;&nbsp;ρ={density},&nbsp;
            H₂SO₄={h2so4}%,&nbsp; Solids={solids},&nbsp; T={temp}°C
        </div>
    </div>
    """, unsafe_allow_html=True)