"""
pages/yield_analysis.py
────────────────────────
Yield Analysis page — OCP Yield Prediction Platform.
Real industrial analytics from plant sensor data (pi_7d.csv).
"""

import numpy as np
import pandas as pd
import streamlit as st
import plotly.graph_objects as go

# ─────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Yield Analysis — OCP Platform",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────────────────────────────
# THEME CONSTANTS
# ─────────────────────────────────────────────────────────────────────────────
ACCENT   = "#1a3a6b"
GREEN    = "#16a34a"
BLUE     = "#1d4ed8"
ORANGE   = "#d97706"
RED      = "#dc2626"
GRAY     = "#6b7a99"
GRIDLINE = "#f0f2f6"
WHITE    = "#ffffff"

# ─────────────────────────────────────────────────────────────────────────────
# CSS  — unchanged from project standard
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.stApp { background-color: #f0f2f6; }
.block-container { padding: 2rem 2.5rem; max-width: 1400px; }
#MainMenu, footer { visibility: hidden; }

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
header[data-testid="stHeader"] { background: transparent !important; }
button[kind="header"] { display: flex !important; visibility: visible !important; opacity: 1 !important; z-index: 999999 !important; }
button[kind="header"] svg { color: #1a3a6b !important; fill: #1a3a6b !important; }
button[kind="header"] svg path { stroke: #1a3a6b !important; fill: #1a3a6b !important; }

.kpi-card {
    background: #ffffff; border-radius: 12px; padding: 20px 22px;
    border: 1px solid #e8ecf4; box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}
.kpi-label {
    font-size: 11px; font-weight: 600; letter-spacing: 1.5px;
    text-transform: uppercase; color: #6b7a99; margin-bottom: 8px;
}
.kpi-value { font-family: 'JetBrains Mono', monospace; font-size: 28px; font-weight: 600; color: #1a2b4a; line-height: 1.1; }
.kpi-value.green  { color: #16a34a; }
.kpi-value.blue   { color: #1d4ed8; }
.kpi-value.orange { color: #d97706; }
.kpi-value.red    { color: #dc2626; }
.kpi-delta        { font-size: 12px; color: #6b7a99; margin-top: 6px; }
.kpi-delta.up     { color: #16a34a; }
.kpi-delta.down   { color: #dc2626; }

.white-card {
    background: #ffffff; border-radius: 12px; padding: 24px;
    border: 1px solid #e8ecf4; box-shadow: 0 2px 8px rgba(0,0,0,0.04); margin-bottom: 20px;
}
.card-title {
    font-size: 13px; font-weight: 600; color: #1a2b4a;
    margin-bottom: 16px; padding-bottom: 12px; border-bottom: 1px solid #f0f2f6;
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
def chart_layout(fig: go.Figure, height: int = 320, title: str = "") -> go.Figure:
    fig.update_layout(
        height=height,
        paper_bgcolor=WHITE,
        plot_bgcolor=WHITE,
        template="none",

        font=dict(
            family="Inter",
            color="#1a2b4a",
            size=12
        ),

        title=dict(
            text=title,
            font=dict(size=13, color=GRAY),
            x=0
        ),

        xaxis=dict(
            gridcolor=GRIDLINE,
            linecolor="#e8ecf4",
            tickfont=dict(
                size=11,
                color="#374151"
            ),
            title_font=dict(
                color="#1a2b4a",
                size=12
            ),
            automargin=True
        ),

        yaxis=dict(
            gridcolor=GRIDLINE,
            linecolor="#e8ecf4",
            tickfont=dict(
                size=11,
                color="#374151"
            ),
            title_font=dict(
                color="#1a2b4a",
                size=12
            ),
            automargin=True
        ),

        yaxis2=dict(
            title_font=dict(
                color="#1a2b4a",
                size=12
            ),
            tickfont=dict(
                color="#374151",
                size=11
            )
        ),

        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(
                size=11,
                color="#1a2b4a"
            )
        ),

        hoverlabel=dict(
            font_color="#1a2b4a"
        ),

        margin=dict(
            t=40,
            b=40,
            l=50,
            r=20
        ),
    )

    # Force axis colors
    fig.update_xaxes(
        title_font_color="#1a2b4a",
        tickfont_color="#374151"
    )

    fig.update_yaxes(
        title_font_color="#1a2b4a",
        tickfont_color="#374151"
    )

    return fig

def kpi(label: str, value: str, color: str = "", delta: str = "", delta_dir: str = "") -> str:
    delta_html = f"<div class='kpi-delta {delta_dir}'>{delta}</div>" if delta else ""
    return (
        f"<div class='kpi-card'>"
        f"<div class='kpi-label'>{label}</div>"
        f"<div class='kpi-value {color}'>{value}</div>"
        f"{delta_html}</div>"
    )

# ─────────────────────────────────────────────────────────────────────────────
# DATA LOADING & COLUMN MAPPING
# ─────────────────────────────────────────────────────────────────────────────

# Industrial SO₂ control limit (ppm) — exceedances trigger insight alerts
LIMIT_SO2 = 400

COLUMN_MAP = {
    "01PT046H"   : "Sulfur Pressure",
    "024_B"      : "Sulfur Flow Rate",
    "01PT005H_B" : "Furnace Pressure Differential",
    "01TT103AH"  : "Furnace Outlet Temperature",
    "01TT106AH"  : "1st Catalyst Bed Temperature",
    "01TT107AH"  : "2nd Catalyst Bed Temperature",
    "01TT108AH"  : "3rd Catalyst Bed Temperature",
    "01TT109AH"  : "4th Catalyst Bed Temperature",
    "ENV_003_B"  : "SO₂ Concentration",
}

@st.cache_data
def load_data() -> pd.DataFrame:
    # skiprows=[1] drops the "Aggr" aggregation-type row (row index 1)
    # so pandas reads TAG names as headers and data starts at row 2
    df = pd.read_csv("data/raw/pi_7d.csv", skiprows=[1], low_memory=False)
    df = df.rename(columns=COLUMN_MAP)

    # Detect and safely parse timestamp column
    for ts_col in ["timestamp", "Timestamp", "datetime", "DateTime", "time", "Time"]:
        if ts_col in df.columns:
            df["timestamp"] = pd.to_datetime(df[ts_col], errors="coerce")
            break
    else:
        df["timestamp"] = pd.to_datetime(df.iloc[:, 0], errors="coerce")

    # Drop rows where timestamp could not be parsed
    df = df.dropna(subset=["timestamp"])
    return df.sort_values("timestamp").reset_index(drop=True)


try:
    df = load_data()
except Exception as e:
    st.error(f"Cannot load data/raw/pi_7d.csv — {e}")
    st.stop()

SO2_COL   = "SO₂ Concentration"
FLOW_COL  = "Sulfur Flow Rate" if "Sulfur Flow Rate" in df.columns else None
TEMP_COLS = [c for c in [
    "1st Catalyst Bed Temperature",
    "2nd Catalyst Bed Temperature",
    "3rd Catalyst Bed Temperature",
    "4th Catalyst Bed Temperature",
] if c in df.columns]

# Force all sensor columns to numeric — coerce residual strings to NaN
df[SO2_COL] = pd.to_numeric(df[SO2_COL], errors="coerce")
for col in ([FLOW_COL] if FLOW_COL else []) + TEMP_COLS:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

df_valid = df.dropna(subset=[SO2_COL]).copy()

# ─────────────────────────────────────────────────────────────────────────────
# KPI CALCULATIONS
# ─────────────────────────────────────────────────────────────────────────────
so2      = df_valid[SO2_COL]
avg_so2  = so2.mean()
peak_so2 = so2.max()
min_so2  = so2.min()
std_so2  = so2.std()
cv       = (std_so2 / avg_so2) * 100

# Period-over-period delta (first half vs second half of dataset)
mid        = len(df_valid) // 2
avg_first  = so2.iloc[:mid].mean()
avg_second = so2.iloc[mid:].mean()
delta_pct  = ((avg_second - avg_first) / avg_first) * 100

delta_dir_avg = "up"  if delta_pct >= 0 else "down"
delta_sign    = "▲ +" if delta_pct >= 0 else "▼ "

# Stability — CV-based industrial classification
if cv < 10:
    stab_label, stab_color, stab_dir = "↗ Stable",              "green",  "up"
    stab_delta = f"CV = {cv:.1f}% — process in control"
elif cv < 25:
    stab_label, stab_color, stab_dir = "⚠ Moderate Variability", "orange", "down"
    stab_delta = f"CV = {cv:.1f}% — monitor feed and combustion"
else:
    stab_label, stab_color, stab_dir = "⚠ Process Unstable",     "red",    "down"
    stab_delta = f"CV = {cv:.1f}% — immediate intervention required"

# Exceedance count against real industrial limit
exceed_count = int((df_valid[SO2_COL] > LIMIT_SO2).sum())
exceed_pct   = (exceed_count / len(df_valid)) * 100

# Upper statistical control limit (used only for daily bar coloring)
upper_ctrl = avg_so2 + 2 * std_so2

# ─────────────────────────────────────────────────────────────────────────────
# PAGE HEADER
# ─────────────────────────────────────────────────────────────────────────────
st.markdown('<div style="font-size:26px;font-weight:700;color:#1a2b4a;margin-bottom:4px;">📊 Yield Analysis</div>', unsafe_allow_html=True)
st.markdown('<div style="font-size:14px;color:#6b7a99;margin-bottom:24px;">Historical yield performance and KPI tracking</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# KPI ROW
# ─────────────────────────────────────────────────────────────────────────────
k1, k2, k3, k4 = st.columns(4)
k1.markdown(kpi("Avg SO₂",   f"{avg_so2:.1f} ppm",  "green",
                f"{delta_sign}{abs(delta_pct):.1f}% vs prior period", delta_dir_avg), unsafe_allow_html=True)
k2.markdown(kpi("Peak SO₂",  f"{peak_so2:.1f} ppm", "blue",
                "Max recorded value", "up"), unsafe_allow_html=True)
k3.markdown(kpi("Min SO₂",   f"{min_so2:.1f} ppm",  "orange",
                "Min recorded value", ""), unsafe_allow_html=True)
k4.markdown(kpi("Stability", stab_label, stab_color,
                stab_delta, stab_dir), unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# CHART ROW 1 — SO₂ trend + daily bar
# ─────────────────────────────────────────────────────────────────────────────
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown('<div class="card-title">SO₂ Concentration — Historical Trend</div>', unsafe_allow_html=True)

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df_valid["timestamp"], y=df_valid[SO2_COL],
        fill="tozeroy", fillcolor="rgba(26,61,107,0.07)",
        line=dict(color=ACCENT, width=2), name="SO₂ (ppm)",
    ))

    if FLOW_COL:
        df_flow = df_valid.dropna(subset=[FLOW_COL])
        fig.add_trace(go.Scatter(
            x=df_flow["timestamp"], y=df_flow[FLOW_COL],
            line=dict(color=ORANGE, width=1.5, dash="dot"),
            name="Sulfur Flow Rate", yaxis="y2",
        ))
        fig.update_layout(yaxis2=dict(
            overlaying="y", side="right", title="Flow Rate",
            showgrid=False, tickfont=dict(size=10, color=ORANGE),
        ))

    fig.add_hline(
        y=avg_so2, line_dash="dot", line_color=GREEN, line_width=1,
        annotation_text=f"Avg {avg_so2:.1f}", annotation_font_color=GREEN,
    )
    fig = chart_layout(fig, height=300)
    fig.update_layout(
        yaxis_title="SO₂ (ppm)",
        xaxis_title=""
    )

    fig.update_yaxes(
        title_font=dict(color="#1a2b4a", size=12),
        tickfont=dict(color="#374151", size=11)
    )
    st.plotly_chart(fig, use_container_width=True)
    

with col2:
    st.markdown('<div class="card-title">Daily Average SO₂</div>', unsafe_allow_html=True)

    df_daily              = df_valid.copy()
    df_daily["date"]      = df_daily["timestamp"].dt.date
    daily_avg             = df_daily.groupby("date")[SO2_COL].mean().reset_index()
    daily_avg.columns     = ["date", "avg_so2"]

    bar_colors = [
        GREEN  if v < 350  else
        ORANGE if v < 420  else
        RED
        for v in daily_avg["avg_so2"]
    ]

    fig2 = go.Figure(go.Bar(
        x=daily_avg["date"].astype(str), y=daily_avg["avg_so2"].round(1),
        marker_color=bar_colors,
        text=daily_avg["avg_so2"].round(1).astype(str),
        textposition="outside", textfont=dict(size=9),
    ))
    fig2 = chart_layout(fig2, height=300)
    fig2.update_layout(yaxis_title="SO₂ (ppm)", xaxis=dict(tickangle=-45))
    st.plotly_chart(fig2, use_container_width=True)

# ─────────────────────────────────────────────────────────────────────────────
# CHART ROW 2 — Catalyst bed temperatures (if available)
# ─────────────────────────────────────────────────────────────────────────────
if TEMP_COLS:
    st.markdown('<div class="card-title">Catalyst Bed Temperatures</div>', unsafe_allow_html=True)

    TEMP_COLORS = [ACCENT, BLUE, ORANGE, RED]
    df_temp     = df_valid.dropna(subset=TEMP_COLS, how="all")
    fig_t       = go.Figure()

    for i, col in enumerate(TEMP_COLS):
        fig_t.add_trace(go.Scatter(
            x=df_temp["timestamp"], y=df_temp[col],
            name=col, line=dict(color=TEMP_COLORS[i % 4], width=1.8),
        ))

    fig_t = chart_layout(fig_t, height=260)
    fig_t.update_layout(yaxis_title="Temperature (°C)", xaxis_title="")
    st.plotly_chart(fig_t, use_container_width=True)

# ─────────────────────────────────────────────────────────────────────────────
# INDUSTRIAL INSIGHTS — fully computed from real data
# ─────────────────────────────────────────────────────────────────────────────

# Insight 1 — SO₂ exceedances against industrial limit
if exceed_pct > 5:
    i1_bg, i1_col = "#fee2e2", "#dc2626"
    i1_title = "⚠ High SO₂ Exceedances"
    i1_text  = (
        f"{exceed_count} readings ({exceed_pct:.1f}%) exceeded the {LIMIT_SO2} ppm limit. "
        f"Investigate burner conditions, analyzer drift, or feed interruptions."
    )
elif exceed_pct > 1:
    i1_bg, i1_col = "#fffbeb", "#d97706"
    i1_title = "⚠ Occasional SO₂ Exceedances"
    i1_text  = (
        f"{exceed_count} readings ({exceed_pct:.1f}%) exceeded {LIMIT_SO2} ppm. "
        f"Monitor sulfur feed consistency and furnace draft."
    )
else:
    i1_bg, i1_col = "#f0fdf4", "#16a34a"
    i1_title = "✔ SO₂ Within Control Limits"
    i1_text  = (
        f"Only {exceed_count} readings ({exceed_pct:.1f}%) exceeded the {LIMIT_SO2} ppm threshold. "
        f"Combustion process operating normally."
    )

# Insight 2 — Catalyst bed temperature gradient
if len(TEMP_COLS) >= 2:
    bed_means  = [df_valid[c].mean() for c in TEMP_COLS if c in df_valid.columns]
    temp_diff  = max(bed_means) - min(bed_means)
    worst_bed  = TEMP_COLS[bed_means.index(min(bed_means))].replace(" Catalyst Bed Temperature", "").replace(" Temperature", "")

    if temp_diff > 80:
        i2_bg, i2_col = "#fee2e2", "#dc2626"
        i2_title = "⚠ High Temperature Gradient"
        i2_text  = (
            f"Δ{temp_diff:.0f}°C spread across catalyst beds. "
            f"Uneven gas distribution detected — inspect Bed {worst_bed} for channeling or deactivation."
        )
    elif temp_diff > 40:
        i2_bg, i2_col = "#fffbeb", "#d97706"
        i2_title = "⚠ Moderate Bed Temperature Spread"
        i2_text  = (
            f"Δ{temp_diff:.0f}°C gradient observed. Within tolerance but trending — "
            f"schedule Bed {worst_bed} inspection at next planned shutdown."
        )
    else:
        i2_bg, i2_col = "#f0fdf4", "#16a34a"
        i2_title = "✔ Catalyst Beds Thermally Balanced"
        i2_text  = (
            f"Δ{temp_diff:.0f}°C spread across all beds. "
            f"Uniform gas distribution and catalyst activity confirmed."
        )
else:
    i2_bg, i2_col = "#f8f9fb", GRAY
    i2_title = "ℹ Bed Temperature Data Unavailable"
    i2_text  = "Catalyst bed temperature tags not found in dataset."

# Insight 3 — Trend direction
if delta_pct > 5:
    i3_bg, i3_col = "#fffbeb", "#d97706"
    i3_title = "⚠ Rising SO₂ Trend"
    i3_text  = (
        f"Average SO₂ increased {delta_pct:.1f}% in the second half of the period. "
        f"Check sulfur feed rate, atomizer condition, and furnace temperature setpoints."
    )
elif delta_pct < -5:
    i3_bg, i3_col = "#eff6ff", "#1d4ed8"
    i3_title = "📌 Decreasing SO₂ Trend"
    i3_text  = (
        f"Average SO₂ decreased {abs(delta_pct):.1f}% in the second half. "
        f"Verify sulfur feed consistency — under-firing reduces acid production efficiency."
    )
else:
    i3_bg, i3_col = "#f0fdf4", "#16a34a"
    i3_title = "✔ Stable Operating Conditions"
    i3_text  = (
        f"SO₂ variation of only {abs(delta_pct):.1f}% between periods. "
        f"Process operating steadily within expected range."
    )

st.markdown(f"""
<div class="white-card">
    <div class="card-title">💡 Industrial Insights</div>
    <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px;">
        <div style="background:{i1_bg};border-radius:8px;padding:14px;">
            <div style="font-size:12px;font-weight:600;color:{i1_col};">{i1_title}</div>
            <div style="font-size:13px;color:#374151;margin-top:6px;">{i1_text}</div>
        </div>
        <div style="background:{i2_bg};border-radius:8px;padding:14px;">
            <div style="font-size:12px;font-weight:600;color:{i2_col};">{i2_title}</div>
            <div style="font-size:13px;color:#374151;margin-top:6px;">{i2_text}</div>
        </div>
        <div style="background:{i3_bg};border-radius:8px;padding:14px;">
            <div style="font-size:12px;font-weight:600;color:{i3_col};">{i3_title}</div>
            <div style="font-size:13px;color:#374151;margin-top:6px;">{i3_text}</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)