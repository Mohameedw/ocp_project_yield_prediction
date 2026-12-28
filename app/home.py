"""
home.py
───────
OCP Yield Prediction Platform — Home page.
Streamlit multipage entry point. Visually matches the reference design.
"""

import streamlit as st

# =============================================================================
# PAGE CONFIG
# =============================================================================
st.set_page_config(
    page_title="OCP Yield Prediction Platform",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =============================================================================
# CSS — full faithful recreation of the reference UI
# =============================================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

/* ─────────────────────────────────────────────
   GLOBAL
───────────────────────────────────────────── */

html,
body,
[class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #eef0f5;
}

.block-container {
    padding: 2rem 2.5rem 3rem 2.5rem !important;
    max-width: 1300px !important;
}

#MainMenu,
footer {
    visibility: hidden;
}

/* ─────────────────────────────────────────────
   SIDEBAR
───────────────────────────────────────────── */

[data-testid="stSidebar"] {

    background: linear-gradient(
        180deg,
        #0f2044 0%,
        #1a3a6b 55%,
        #1a5c3a 100%
    ) !important;

    width: 240px !important;

    border-right: none !important;

    overflow-x: hidden !important;
}

/* IMPORTANT */
[data-testid="stSidebar"] > div:first-child {

    background: linear-gradient(
        180deg,
        #0f2044 0%,
        #1a3a6b 55%,
        #1a5c3a 100%
    ) !important;

    padding: 0 !important;

    overflow-x: hidden !important;
}

/* Hide default nav */

[data-testid="stSidebarNav"] {
    display: none !important;
}
/* ─────────────────────────────────────────────
   NAV LINKS
───────────────────────────────────────────── */

[data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"] {

    display: flex !important;
    align-items: center !important;

    gap: 8px !important;

    padding: 8px 14px !important;

    margin: 2px 14px !important;

    border-radius: 10px !important;

    font-size: 13px !important;

    font-weight: 500 !important;

    color: #c7d6f3 !important;

    text-decoration: none !important;

    background: transparent !important;

    border: 1px solid transparent !important;

    transition: all 0.16s ease !important;
}

/* Hover */

[data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"]:hover {

    background: rgba(255,255,255,0.05) !important;

    color: #ffffff !important;
}

/* Active */

[data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"][aria-current="page"] {

    background: rgba(255,255,255,0.08) !important;

    color: #ffffff !important;

    font-weight: 600 !important;
}

/* Remove streamlit icon */

[data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"] svg {
    display: none !important;
}

/* Bullet */

[data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"]::before {

    content: "";

    width: 7px;
    height: 7px;

    border-radius: 50%;

    background: rgba(255,255,255,0.20);

    flex-shrink: 0;
}

/* Active bullet */

[data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"][aria-current="page"]::before {

    background: #ff6262;

    box-shadow: 0 0 8px rgba(255,98,98,0.5);
}
/* ─────────────────────────────────────────────
   HERO BANNER
───────────────────────────────────────────── */

.hero-banner {

    background: linear-gradient(
        135deg,
        #0f2044 0%,
        #1a3a6b 45%,
        #1a5c3a 100%
    );

    border-radius: 14px;

    padding: 44px 52px;

    margin-bottom: 28px;

    position: relative;

    overflow: hidden;
}

.hero-banner::before {

    content: '';

    position: absolute;

    top: -70px;
    right: -70px;

    width: 340px;
    height: 340px;

    border-radius: 50%;

    background: rgba(255,255,255,0.025);

    pointer-events: none;
}

.hero-tag {

    font-size: 10.5px;

    font-weight: 600;

    letter-spacing: 2.5px;

    text-transform: uppercase;

    color: #7db8a0;

    margin-bottom: 14px;
}

.hero-title {

    font-size: 40px;

    font-weight: 700;

    color: #ffffff;

    line-height: 1.15;

    letter-spacing: -0.5px;

    margin-bottom: 14px;
}

.hero-title .green {
    color: #4ade80;
}

.hero-sub {

    max-width: 580px;

    font-size: 15px;

    line-height: 1.75;

    font-weight: 300;

    color: #8fb8d4;

    margin-bottom: 26px;
}

/* Badges */

.hero-badges {

    display: flex;

    gap: 10px;

    flex-wrap: wrap;
}

.hero-badge {

    display: inline-flex;

    align-items: center;

    gap: 6px;

    padding: 6px 16px;

    border-radius: 20px;

    background: rgba(255,255,255,0.08);

    border: 1px solid rgba(255,255,255,0.18);

    color: #d0e8ff;

    font-size: 12px;

    font-weight: 500;
}

/* ─────────────────────────────────────────────
   SECTION TITLE
───────────────────────────────────────────── */

.section-header {

    font-size: 11px;

    font-weight: 700;

    letter-spacing: 2.5px;

    text-transform: uppercase;

    color: #8a94aa;

    margin-top: 4px;

    margin-bottom: 18px;
}

/* ─────────────────────────────────────────────
   APP CARDS
───────────────────────────────────────────── */

.app-card {

    background: #ffffff;

    border-radius: 12px;

    padding: 26px 26px 22px 26px;

    border: 1px solid #e4e8f0;

    box-shadow: 0 2px 10px rgba(0,0,0,0.045);

    position: relative;

    min-height: 160px;

    transition:
        box-shadow 0.2s ease,
        transform 0.2s ease,
        border-color 0.2s ease;
}

.app-card:hover {

    transform: translateY(-3px);

    border-color: #b0c4e4;

    box-shadow: 0 10px 32px rgba(0,0,0,0.10);
}

/* Card icon */

.app-card-icon {

    display: block;

    font-size: 26px;

    line-height: 1;

    margin-bottom: 14px;
}

/* Card title */

.app-card-title {

    font-size: 15px;

    font-weight: 600;

    color: #1a2b4a;

    line-height: 1.3;

    margin-bottom: 8px;
}

/* Card description */

.app-card-desc {

    font-size: 13px;

    line-height: 1.65;

    color: #6b7a99;
}

/* ─────────────────────────────────────────────
   BADGES
───────────────────────────────────────────── */

.live-badge,
.soon-badge {

    position: absolute;

    top: 18px;
    right: 18px;

    padding: 3px 10px;

    border-radius: 20px;

    font-size: 10px;

    font-weight: 700;

    letter-spacing: 0.4px;
}

.live-badge {

    background: #dcfce7;

    color: #15803d;
}

.soon-badge {

    background: #f1f5f9;

    color: #94a3b8;
}

/* ─────────────────────────────────────────────
   CLICKABLE CARD
───────────────────────────────────────────── */

.card-link {

    display: block;

    text-decoration: none !important;

    cursor: pointer;
}

.card-link:hover {
    text-decoration: none !important;
}

.card-link .app-card {

    transition: all 0.2s ease;
}

.card-link:hover .app-card {

    transform: translateY(-4px);

    border-color: #b5c7e6;

    box-shadow: 0 14px 35px rgba(0,0,0,0.12);
}
/* ─────────────────────────────────────────────
   FIX SIDEBAR TOGGLE BUTTON
───────────────────────────────────────────── */

button[kind="header"] {

    visibility: visible !important;

    display: flex !important;

    opacity: 1 !important;

    z-index: 999999 !important;
}

/* Keep top toolbar visible */

[data-testid="stHeader"] {

    background: transparent !important;
    
}


</style>

""", unsafe_allow_html=True)

# =============================================================================
# SIDEBAR
# =============================================================================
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
        ("🏠",  "Home",           "home.py"),
        ("📊",  "Yield Analysis",  "pages/yield_analysis.py"),
        ("🧪",  "ACP Modeling",  "pages/acp_modeling.py"),
        ("📈",  "Yield Modeling",  "pages/yield_modeling.py"),
    ]
    for icon, label, path in NAV:
        st.page_link(path, label=f"{icon} {label}")

    st.markdown("""
    <div style="position:fixed; bottom:24px; left:0; width:240px; text-align:center; padding:0 16px;">
        <div style="height:1px; background:rgba(255,255,255,0.1); margin-bottom:14px;"></div>
        <div style="font-size:13px; font-weight:700; color:#ffffff;">OCP</div>
        <div style="font-size:10px; color:#7db8a0; letter-spacing:1.5px;">Yield Platform · v1.0</div>
    </div>
    """, unsafe_allow_html=True)

# =============================================================================
# HERO BANNER
# =============================================================================
st.markdown("""
<div class="hero-banner">
    <div class="hero-tag">OCP Group · Industrial AI Division</div>
    <div class="hero-title">OCP Yield <span class="green">Prediction</span> Platform</div>
    <div class="hero-sub">
        Machine learning platform for real-time monitoring, prediction and optimization
        of industrial sulfuric acid processes at MP1.
    </div>
    <div class="hero-badges">
        <span class="hero-badge">🤖 Machine Learning</span>
        <span class="hero-badge">📡 Prediction Models</span>
        <span class="hero-badge">🏭 Industrial Analytics</span>
    </div>
</div>
""", unsafe_allow_html=True)

# =============================================================================
# CARDS GRID
# =============================================================================

st.markdown(
    '<div class="section-header">Available Applications</div>',
    unsafe_allow_html=True
)

CARDS = [
    ("📊", "Yield Analysis",
     "Analyze yield KPIs and historical process performance over time.",
     "pages/yield_analysis.py"),

    ("🧪", "ACP Modeling",
    "Predict and optimize P₂O₅ process parameters and acid consumption.",
     "pages/acp_modeling.py"),

    ("📈", "Yield Modeling",
     "Compare and evaluate machine learning models on process data.",
     "pages/yield_modeling.py"),


]

for row_start in range(0, len(CARDS), 3):

    cols = st.columns(3, gap="medium")

    for col, (icon, title, desc, path) in zip(
        cols,
        CARDS[row_start : row_start + 3]
    ):

        with col:

            st.markdown(f"""
            <div class="card-wrapper">
                <div class="app-card">
                    <span class="app-card-icon">{icon}</span>
                    <div class="app-card-title">{title}</div>
                    <div class="app-card-desc">{desc}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.page_link(
                path,
                label="",
                use_container_width=True
            )

    st.markdown(
        "<div style='height:6px'></div>",
        unsafe_allow_html=True
    )