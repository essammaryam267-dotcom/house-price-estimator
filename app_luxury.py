import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patheffects as path_effects

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================
st.set_page_config(
    page_title="House-Size Price Trend Estimator | Calculus Project",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==================================================
# 2. SCULPTED SVG ICONS WITH GROUNDED DROP SHADOWS
# ==================================================
def sculpted_icon(kind: str, tone: str = "emerald", size: str = "md") -> str:
    """Renders a crisp SVG icon in Emerald/Champagne/Slate with grounded shadow depth."""
    tones = {
        "emerald": {
            "stroke": "#5EEAD4",
            "bg": "rgba(20, 184, 166, 0.14)",
            "border": "rgba(94, 234, 212, 0.45)",
            "shadow": "0 14px 24px rgba(0, 0, 0, 0.72), 0 4px 12px rgba(20, 184, 166, 0.22)",
        },
        "gold": {
            "stroke": "#F3D06B",
            "bg": "rgba(212, 175, 55, 0.15)",
            "border": "rgba(243, 208, 107, 0.48)",
            "shadow": "0 14px 24px rgba(0, 0, 0, 0.72), 0 4px 12px rgba(212, 175, 55, 0.22)",
        },
        "mint": {
            "stroke": "#6EE7B7",
            "bg": "rgba(16, 185, 129, 0.14)",
            "border": "rgba(110, 231, 183, 0.45)",
            "shadow": "0 14px 24px rgba(0, 0, 0, 0.72), 0 4px 12px rgba(16, 185, 129, 0.22)",
        },
        "silver": {
            "stroke": "#E2E8F0",
            "bg": "rgba(148, 163, 184, 0.14)",
            "border": "rgba(226, 232, 240, 0.36)",
            "shadow": "0 14px 24px rgba(0, 0, 0, 0.72), 0 4px 10px rgba(148, 163, 184, 0.16)",
        },
    }
    t = tones.get(tone, tones["emerald"])
    px = 50 if size == "lg" else 38
    sw = 23 if size == "lg" else 18
    extra_cls = "sculpt-lg" if size == "lg" else ""

    paths = {
        "crest": (
            f'<svg width="{sw}" height="{sw}" viewBox="0 0 24 24" fill="none" stroke="{t["stroke"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
            '<polygon points="12 2 21 7 21 17 12 22 3 17 3 7 12 2"/><circle cx="12" cy="12" r="3"/>'
            '</svg>'
        ),
        "curve": (
            f'<svg width="{sw}" height="{sw}" viewBox="0 0 24 24" fill="none" stroke="{t["stroke"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M3 18c3.5-11 7-14 18-14"/><line x1="3" y1="20" x2="21" y2="20"/>'
            '</svg>'
        ),
        "tangent": (
            f'<svg width="{sw}" height="{sw}" viewBox="0 0 24 24" fill="none" stroke="{t["stroke"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M4 19c3-8 7-13 16-14"/><line x1="3" y1="15" x2="21" y2="7"/><circle cx="12" cy="11" r="2.2" fill="' + t["stroke"] + '"/>'
            '</svg>'
        ),
        "peak": (
            f'<svg width="{sw}" height="{sw}" viewBox="0 0 24 24" fill="none" stroke="{t["stroke"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M12 3l2.4 5 5.6.8-4 3.9.9 5.5L12 15.6 7.1 18.2l.9-5.5-4-3.9 5.6-.8L12 3z"/>'
            '</svg>'
        ),
        "dial": (
            f'<svg width="{sw}" height="{sw}" viewBox="0 0 24 24" fill="none" stroke="{t["stroke"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
            '<line x1="4" y1="7" x2="20" y2="7"/><line x1="4" y1="17" x2="20" y2="17"/><circle cx="9" cy="7" r="2.5" fill="#0D1514"/><circle cx="15" cy="17" r="2.5" fill="#0D1514"/>'
            '</svg>'
        ),
        "home": (
            f'<svg width="{sw}" height="{sw}" viewBox="0 0 24 24" fill="none" stroke="{t["stroke"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M3 11l9-8 9 8"/><path d="M5 10v10h14V10"/><rect x="10" y="14" width="4" height="6"/>'
            '</svg>'
        ),
        "rate": (
            f'<svg width="{sw}" height="{sw}" viewBox="0 0 24 24" fill="none" stroke="{t["stroke"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
            '<polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/>'
            '</svg>'
        ),
        "grid": (
            f'<svg width="{sw}" height="{sw}" viewBox="0 0 24 24" fill="none" stroke="{t["stroke"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
            '<rect x="3" y="3" width="18" height="18" rx="2"/><line x1="3" y1="9" x2="21" y2="9"/><line x1="3" y1="15" x2="21" y2="15"/><line x1="9" y1="3" x2="9" y2="21"/><line x1="15" y1="3" x2="15" y2="21"/>'
            '</svg>'
        ),
        "note": (
            f'<svg width="{sw}" height="{sw}" viewBox="0 0 24 24" fill="none" stroke="{t["stroke"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="8" y1="13" x2="16" y2="13"/><line x1="8" y1="17" x2="13" y2="17"/>'
            '</svg>'
        ),
    }
    svg_inner = paths.get(kind, paths["crest"])
    return (
        f'<span class="sculpt-icon {extra_cls}" style="width:{px}px;height:{px}px;'
        f'background:{t["bg"]};border:1px solid {t["border"]};box-shadow:{t["shadow"]};">'
        f'{svg_inner}</span>'
    )

# ==================================================
# 3. EMERALD & CHAMPAGNE GOLD DESIGN SYSTEM
# ==================================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=IBM+Plex+Mono:wght@500;700&display=swap');

    @keyframes emergeSoft {
        from { opacity: 0; transform: translateY(16px); }
        to { opacity: 1; transform: translateY(0); }
    }

    @keyframes slowAtmosphere {
        0% { background-position: 12% 18%, 88% 82%, 50% 45%; }
        50% { background-position: 84% 22%, 16% 78%, 50% 58%; }
        100% { background-position: 12% 18%, 88% 82%, 50% 45%; }
    }

    @keyframes levitate {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-5px); }
    }

    /* Alive Eye-Friendly Deep Slate-Emerald Canvas */
    .stApp {
        background-color: #090E0F;
        background-image:
            radial-gradient(circle at 14% 18%, rgba(20, 184, 166, 0.16) 0%, transparent 44%),
            radial-gradient(circle at 86% 80%, rgba(212, 175, 55, 0.12) 0%, transparent 46%),
            radial-gradient(circle at 50% 48%, rgba(16, 185, 129, 0.08) 0%, transparent 58%);
        background-size: 165% 165%, 165% 165%, 140% 140%;
        animation: slowAtmosphere 20s ease-in-out infinite;
        color: #F1F5F9;
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    header[data-testid="stHeader"] { background: transparent; }

    .block-container {
        max-width: 1280px;
        padding-top: 1.6rem;
        padding-bottom: 4rem;
    }

    /* Sculpted Floating Icons */
    .sculpt-icon {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        border-radius: 16px;
        flex-shrink: 0;
        animation: levitate 4.4s ease-in-out infinite;
        transition: transform 0.28s cubic-bezier(0.22, 1, 0.36, 1);
    }

    .sculpt-lg { border-radius: 20px; }

    .bento-card:hover .sculpt-icon,
    .editorial-hero:hover .sculpt-icon {
        transform: translateY(-4px) scale(1.06);
    }

    /* Top Academic Strip */
    .acad-strip {
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 12px;
        background: rgba(15, 24, 26, 0.90);
        border: 1px solid rgba(94, 234, 212, 0.22);
        border-radius: 20px;
        padding: 12px 20px;
        margin-bottom: 18px;
        box-shadow: 0 12px 28px rgba(0, 0, 0, 0.45);
        animation: emergeSoft 0.55s ease-out;
    }

    .acad-pill {
        font-size: 12.5px;
        font-weight: 700;
        color: #5EEAD4;
        letter-spacing: 0.6px;
        text-transform: uppercase;
    }

    .acad-student {
        font-size: 13px;
        color: #E2E8F0;
        font-weight: 600;
    }

    .acad-student span {
        font-family: 'IBM Plex Mono', monospace;
        color: #F3D06B;
        font-weight: 700;
    }

    /* Editorial Hero Card */
    .editorial-hero {
        background: linear-gradient(125deg, rgba(16, 28, 31, 0.94) 0%, rgba(11, 18, 20, 0.97) 65%, rgba(22, 34, 30, 0.90) 100%);
        border: 1px solid rgba(243, 208, 107, 0.30);
        border-radius: 28px;
        padding: 34px 38px;
        margin-bottom: 26px;
        box-shadow: 0 22px 50px rgba(0, 0, 0, 0.55);
        animation: emergeSoft 0.7s ease-out;
    }

    .hero-eyebrow {
        font-family: 'IBM Plex Mono', monospace;
        font-size: 11.5px;
        font-weight: 700;
        letter-spacing: 2.2px;
        color: #F3D06B;
        text-transform: uppercase;
        margin-bottom: 8px;
    }

    .hero-h1 {
        font-family: 'Cormorant Garamond', serif;
        font-size: 42px;
        font-weight: 700;
        color: #F8FAFC !important;
        line-height: 1.15;
        margin: 0 0 12px 0;
        letter-spacing: 0.3px;
    }

    .hero-desc {
        font-size: 15px;
        line-height: 1.78;
        color: #CBD5E1;
        margin: 0;
        max-width: 900px;
    }

    /* Section Title Row */
    .sec-row {
        display: flex;
        align-items: center;
        gap: 14px;
        margin: 32px 0 16px 0;
        animation: emergeSoft 0.6s ease-out;
    }

    .sec-tag {
        font-family: 'IBM Plex Mono', monospace;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 2px;
        color: #5EEAD4;
        text-transform: uppercase;
        display: block;
    }

    .sec-h2 {
        font-family: 'Cormorant Garamond', serif;
        font-size: 28px;
        font-weight: 700;
        color: #F8FAFC;
        margin: 0;
        line-height: 1.2;
    }

    /* Bento Cards */
    .bento-card {
        background: linear-gradient(160deg, rgba(16, 27, 30, 0.90), rgba(10, 16, 18, 0.95));
        border: 1px solid rgba(148, 163, 184, 0.16);
        border-radius: 26px;
        padding: 24px 24px;
        min-height: 156px;
        box-shadow: 0 16px 36px rgba(0, 0, 0, 0.45);
        transition: all 0.32s cubic-bezier(0.22, 1, 0.36, 1);
        animation: emergeSoft 0.75s ease-out;
    }

    .bento-card:hover {
        transform: translateY(-5px);
        border-color: rgba(94, 234, 212, 0.45);
        box-shadow: 0 22px 44px rgba(0, 0, 0, 0.60);
    }

    .bento-head {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 10px;
    }

    .bento-label {
        font-family: 'IBM Plex Mono', monospace;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 1.4px;
        color: #94A3B8;
        text-transform: uppercase;
    }

    .bento-num {
        font-family: 'IBM Plex Mono', monospace;
        font-size: 31px;
        font-weight: 700;
        color: #F8FAFC;
        margin: 12px 0 6px 0;
    }

    .bento-caption {
        font-size: 12.5px;
        color: #94A3B8;
        font-weight: 500;
    }

    .c-teal { color: #5EEAD4 !important; }
    .c-gold { color: #F3D06B !important; }
    .c-mint { color: #6EE7B7 !important; }

    /* Custom Emerald & Gold Slider (Zero Red/Terracotta) */
    div[data-testid="stSlider"] [data-baseweb="slider"] > div > div {
        background: linear-gradient(90deg, #14B8A6 0%, #F3D06B 100%) !important;
        height: 7px !important;
        border-radius: 999px !important;
    }

    div[data-testid="stSlider"] [data-baseweb="slider"] [role="slider"] {
        background-color: #F3D06B !important;
        border: 3px solid #090E0F !important;
        width: 22px !important;
        height: 22px !important;
        box-shadow: 0 0 0 4px rgba(243, 208, 107, 0.25), 0 8px 16px rgba(0, 0, 0, 0.65) !important;
        transition: transform 0.2s ease !important;
    }

    div[data-testid="stSlider"] [data-baseweb="slider"] [role="slider"]:hover {
        transform: scale(1.15) !important;
    }

    div[data-testid="stSlider"] [data-testid="stThumbValue"],
    div[data-testid="stSlider"] div[style*="color: rgb(255, 75, 75)"] {
        color: #F3D06B !important;
        font-family: 'IBM Plex Mono', monospace !important;
        font-weight: 700 !important;
    }

    .meter-track {
        width: 100%;
        height: 9px;
        background: rgba(148, 163, 184, 0.12);
        border: 1px solid rgba(148, 163, 184, 0.18);
        border-radius: 999px;
        overflow: hidden;
        margin-top: 10px;
    }

    .meter-fill {
        height: 100%;
        border-radius: 999px;
        background: linear-gradient(90deg, #14B8A6, #F3D06B);
        transition: width 0.35s ease;
    }

    /* Action Button */
    .stButton > button {
        background: linear-gradient(135deg, #F3D06B 0%, #D4AF37 100%);
        color: #090E0F !important;
        border: none;
        border-radius: 16px;
        min-height: 48px;
        font-weight: 800;
        font-size: 14.5px;
        letter-spacing: 0.4px;
        transition: all 0.28s ease;
        box-shadow: 0 10px 24px rgba(212, 175, 55, 0.28);
    }

    .stButton > button:hover {
        background: linear-gradient(135deg, #FCE08B 0%, #E5BE46 100%);
        transform: translateY(-2px);
        box-shadow: 0 14px 30px rgba(243, 208, 107, 0.38);
    }

    /* Decision & Scope Callouts */
    .decision-card {
        background: linear-gradient(135deg, rgba(16, 29, 32, 0.92), rgba(10, 17, 19, 0.96));
        border-left: 5px solid #5EEAD4;
        border-top: 1px solid rgba(94, 234, 212, 0.22);
        border-right: 1px solid rgba(94, 234, 212, 0.22);
        border-bottom: 1px solid rgba(94, 234, 212, 0.22);
        border-radius: 22px;
        padding: 24px 28px;
        box-shadow: 0 16px 36px rgba(0, 0, 0, 0.45);
        animation: emergeSoft 0.8s ease-out;
    }

    .scope-note {
        background: rgba(243, 208, 107, 0.08);
        border: 1px solid rgba(243, 208, 107, 0.34);
        border-radius: 20px;
        padding: 16px 22px;
        color: #FDE68A;
        font-size: 13.5px;
        line-height: 1.68;
        margin-top: 14px;
    }

    div[data-testid="stExpander"] {
        background: rgba(13, 21, 23, 0.90);
        border: 1px solid rgba(94, 234, 212, 0.22);
        border-radius: 22px;
        overflow: hidden;
    }

    hr {
        border-color: rgba(148, 163, 184, 0.14);
        margin: 2rem 0;
    }

    .foot-note {
        text-align: center;
        padding: 26px 14px 8px 14px;
        color: #94A3B8;
        font-size: 13px;
        border-top: 1px solid rgba(243, 208, 107, 0.22);
        margin-top: 38px;
    }
</style>
""", unsafe_allow_html=True)

# ==================================================
# 4. ACADEMIC BAR & EDITORIAL HEADER
# ==================================================
st.markdown(f"""
<div class="acad-strip">
    <div class="acad-pill">Horus University • Faculty of Artificial Intelligence</div>
    <div class="acad-student">Student: <strong>Mariam Essam Abd Al Aty</strong> &nbsp;|&nbsp; ID: <span>8261128</span></div>
</div>

<div class="editorial-hero">
    <div style="display:flex; align-items:flex-start; justify-content:space-between; gap:18px; flex-wrap:wrap;">
        <div style="flex:1; min-width:280px;">
            <div class="hero-eyebrow">CALCULUS • LEVEL ONE • PROJECT 02</div>
            <h1 class="hero-h1">House-Size Price Trend Estimator</h1>
            <p class="hero-desc">
                An interactive single-variable calculus application investigating how residential floor area relates to an illustrative property price index.
                Demonstrates quadratic modeling, marginal rates of change via first derivatives, stationary-point optimization via second derivatives,
                domain-range analysis, and clear engineering rationale.
            </p>
        </div>
        <div>{sculpted_icon("crest", "gold", "lg")}</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ==================================================
# 5. SECTION 01: MATHEMATICAL MODEL
# ==================================================
st.markdown(f"""
<div class="sec-row">
    {sculpted_icon("curve", "emerald", "md")}
    <div>
        <span class="sec-tag">01 / Mathematical Model</span>
        <h2 class="sec-h2">Function &amp; Derivative Equations</h2>
    </div>
</div>
""", unsafe_allow_html=True)

m1, m2, m3 = st.columns(3)

with m1:
    st.markdown(
        f'<div class="bento-card"><div class="bento-head"><span class="bento-label c-gold">GIVEN MODEL y(x)</span>{sculpted_icon("curve", "gold", "md")}</div>',
        unsafe_allow_html=True,
    )
    st.latex(r"y(x) = -0.5x^2 + 12x + 40")
    st.markdown('<div class="bento-caption">Quadratic function with downward curvature (a = -0.5 &lt; 0)</div></div>', unsafe_allow_html=True)

with m2:
    st.markdown(
        f'<div class="bento-card"><div class="bento-head"><span class="bento-label c-teal">FIRST DERIVATIVE y&prime;(x)</span>{sculpted_icon("tangent", "emerald", "md")}</div>',
        unsafe_allow_html=True,
    )
    st.latex(r"\frac{dy}{dx} = y'(x) = -x + 12")
    st.markdown('<div class="bento-caption">Rate of change of price index per +10 m² area unit</div></div>', unsafe_allow_html=True)

with m3:
    st.markdown(
        f'<div class="bento-card"><div class="bento-head"><span class="bento-label c-mint">SECOND DERIVATIVE y&Prime;(x)</span>{sculpted_icon("peak", "mint", "md")}</div>',
        unsafe_allow_html=True,
    )
    st.latex(r"\frac{d^2y}{dx^2} = y''(x) = -1 < 0")
    st.markdown('<div class="bento-caption">Concave down everywhere → Stationary point is a maximum</div></div>', unsafe_allow_html=True)

st.caption("x = floor area (in units of 10 m², i.e., x = Area / 10)  |  y = illustrative price index (arbitrary units).")

# ==================================================
# 6. SECTION 02: INPUT PANEL
# ==================================================
st.markdown(f"""
<div class="sec-row">
    {sculpted_icon("dial", "gold", "md")}
    <div>
        <span class="sec-tag">02 / Input Control</span>
        <h2 class="sec-h2">Floor Area Selection</h2>
    </div>
</div>
""", unsafe_allow_html=True)

in1, in2 = st.columns([1.4, 1])

with in1:
    st.markdown('<div class="bento-card">', unsafe_allow_html=True)
    area = st.slider(
        "Floor Area (m²):",
        min_value=20,
        max_value=160,
        value=80,
        step=5,
        help="Select floor area in m² (corresponds to x = 2 to 16)."
    )
    pct = ((area - 20) / (160 - 20)) * 100
    st.markdown(f"""
    <div style="display:flex; justify-content:space-between; font-size:12px; color:#94A3B8; margin-top:4px;">
        <span>20 m² (x = 2)</span>
        <span style="color:#F3D06B; font-weight:700;">{area} m² ({pct:.0f}% of range)</span>
        <span>160 m² (x = 16)</span>
    </div>
    <div class="meter-track"><div class="meter-fill" style="width:{pct:.1f}%;"></div></div>
    <div style="margin-top:16px;">
    """, unsafe_allow_html=True)
    st.button("Calculate Trend & Derivative", use_container_width=True)
    st.markdown('</div></div>', unsafe_allow_html=True)

with in2:
    x_val = area / 10.0
    st.markdown(f"""
    <div class="bento-card" style="display:flex; flex-direction:column; justify-content:center; min-height:190px;">
        <div class="bento-head">
            <span class="bento-label">MODEL VARIABLE x</span>
            {sculpted_icon("note", "silver", "md")}
        </div>
        <div class="bento-num c-gold">x = {x_val:.2f}</div>
        <div class="bento-caption">Computed as Area / 10 (sample range x ∈ [2, 16])</div>
    </div>
    """, unsafe_allow_html=True)

# ==================================================
# 7. CALCULUS COMPUTATIONS
# ==================================================
x = area / 10.0
y = -0.5 * (x ** 2) + 12 * x + 40
dy_dx = -x + 12
per_m2 = dy_dx / 10.0

x_star = 12.0
area_star = 120.0
y_star = -0.5 * (x_star ** 2) + 12 * x_star + 40  # 112.0

# ==================================================
# 8. SECTION 03: RESULTS PANEL
# ==================================================
st.markdown(f"""
<div class="sec-row">
    {sculpted_icon("rate", "emerald", "md")}
    <div>
        <span class="sec-tag">03 / Results Panel</span>
        <h2 class="sec-h2">Estimated Index, Marginal Change &amp; Stationary Point</h2>
    </div>
</div>
""", unsafe_allow_html=True)

r1, r2, r3, r4 = st.columns(4)

with r1:
    st.markdown(f"""
    <div class="bento-card">
        <div class="bento-head"><span class="bento-label">PRICE INDEX y(x)</span>{sculpted_icon("home", "silver", "md")}</div>
        <div class="bento-num">{y:.2f}</div>
        <div class="bento-caption">At {area} m² (x = {x:.1f})</div>
    </div>
    """, unsafe_allow_html=True)

with r2:
    slope_cls = "c-mint" if dy_dx > 0 else ("c-gold" if dy_dx < 0 else "c-teal")
    slope_tone = "mint" if dy_dx > 0 else ("gold" if dy_dx < 0 else "emerald")
    st.markdown(f"""
    <div class="bento-card">
        <div class="bento-head"><span class="bento-label">MARGINAL CHANGE y&prime;(x)</span>{sculpted_icon("rate", slope_tone, "md")}</div>
        <div class="bento-num {slope_cls}">{dy_dx:+.2f}</div>
        <div class="bento-caption">Per +10 m² ({per_m2:+.3f} per m²)</div>
    </div>
    """, unsafe_allow_html=True)

with r3:
    st.markdown(f"""
    <div class="bento-card">
        <div class="bento-head"><span class="bento-label">STATIONARY AREA</span>{sculpted_icon("tangent", "emerald", "md")}</div>
        <div class="bento-num c-teal">{area_star:.0f} m²</div>
        <div class="bento-caption">At x* = 12 where y&prime;(x) = 0</div>
    </div>
    """, unsafe_allow_html=True)

with r4:
    st.markdown(f"""
    <div class="bento-card">
        <div class="bento-head"><span class="bento-label">MAXIMUM INDEX y(12)</span>{sculpted_icon("peak", "gold", "md")}</div>
        <div class="bento-num c-gold">{y_star:.2f}</div>
        <div class="bento-caption">Global maximum of the model</div>
    </div>
    """, unsafe_allow_html=True)

# ==================================================
# 9. SECTION 04: VISUALIZATION WITH TANGENT LINE
# ==================================================
st.markdown(f"""
<div class="sec-row">
    {sculpted_icon("grid", "emerald", "md")}
    <div>
        <span class="sec-tag">04 / Visualization</span>
        <h2 class="sec-h2">Model Curve, Tangent Line &amp; Stationary Maximum</h2>
    </div>
</div>
""", unsafe_allow_html=True)

x_grid = np.linspace(2, 16, 400)
area_grid = x_grid * 10
y_grid = -0.5 * (x_grid ** 2) + 12 * x_grid + 40

x_tan = np.linspace(max(2, x - 2.4), min(16, x + 2.4), 100)
area_tan = x_tan * 10
y_tan = y + dy_dx * (x_tan - x)

fig, ax = plt.subplots(figsize=(12.5, 5.3), dpi=150)
fig.patch.set_facecolor("#0E1517")
ax.set_facecolor("#131D20")

ax.fill_between(area_grid[area_grid <= 120], y_grid[area_grid <= 120], 35,
                color="#14B8A6", alpha=0.11, label="Increasing (y' > 0)")
ax.fill_between(area_grid[area_grid >= 120], y_grid[area_grid >= 120], 35,
                color="#F3D06B", alpha=0.09, label="Decreasing (y' < 0)")

curve_line, = ax.plot(area_grid, y_grid, color="#5EEAD4", linewidth=3.0,
                      label="Model: y = -0.5x² + 12x + 40", zorder=3)
curve_line.set_path_effects([path_effects.SimpleLineShadow(offset=(0, -2), alpha=0.38), path_effects.Normal()])

ax.plot(area_tan, y_tan, color="#F3D06B", linestyle="--", linewidth=2.3,
        label=f"Tangent at {area} m² (Slope = {dy_dx:+.2f})", zorder=4)

ax.axvline(120, color="#F3D06B", linestyle=":", linewidth=1.3, alpha=0.7)
ax.axvline(area, color="#6EE7B7", linestyle=":", linewidth=1.1, alpha=0.5)

ax.scatter([120], [112], color="#F3D06B", edgecolors="#0E1517", linewidths=2,
           marker="*", s=340, label="Maximum Point (120 m², 112.0)", zorder=6)

ax.scatter([area], [y], color="#6EE7B7", edgecolors="#0E1517", linewidths=2.2,
           s=150, label=f"Selected Area ({area} m², {y:.2f})", zorder=7)

ax.annotate(
    f"Stationary Max\n(120 m², 112)",
    xy=(120, 112), xytext=(126, 105),
    color="#F3D06B", fontsize=9.5, fontweight="bold",
    arrowprops=dict(arrowstyle="->", color="#F3D06B", lw=1.3)
)

ax.annotate(
    f"Area: {area} m²\ny = {y:.2f} | y' = {dy_dx:+.2f}",
    xy=(area, y), xytext=(min(area + 8, 132), max(y - 14, 44)),
    color="#F8FAFC", fontsize=9.5, fontweight="bold",
    bbox=dict(boxstyle="round,pad=0.4", facecolor="#172428", edgecolor="#6EE7B7", alpha=0.95),
    arrowprops=dict(arrowstyle="->", color="#6EE7B7", lw=1.3)
)

ax.set_title("Illustrative Price Index vs. Floor Area", color="#F8FAFC", fontsize=15, fontweight="bold", pad=16)
ax.set_xlabel("Floor Area (m²)  [10 × x]", color="#CBD5E1", fontsize=11, fontweight="bold", labelpad=10)
ax.set_ylabel("Illustrative Price Index (y)", color="#CBD5E1", fontsize=11, fontweight="bold", labelpad=10)
ax.set_xlim(18, 162)
ax.set_ylim(38, 122)
ax.tick_params(colors="#94A3B8", labelsize=10)
ax.grid(True, color="#233338", linestyle="--", linewidth=0.8, alpha=0.55)

for spine in ax.spines.values():
    spine.set_color("#233338")
    spine.set_linewidth(1.2)

ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.26), ncol=3,
          facecolor="#152023", edgecolor="#F3D06B", labelcolor="#F1F5F9", fontsize=9.2, frameon=True)

st.pyplot(fig, use_container_width=True)
plt.close(fig)

# ==================================================
# 10. SECTION 05: DECISION MESSAGE & VALUATION WARNING
# ==================================================
st.markdown(f"""
<div class="sec-row">
    {sculpted_icon("note", "gold", "md")}
    <div>
        <span class="sec-tag">05 / Decision Message</span>
        <h2 class="sec-h2">Plain-Language Interpretation</h2>
    </div>
</div>
""", unsafe_allow_html=True)

if dy_dx > 0:
    status_label = "INCREASING RATE OF CHANGE  •  y'(x) > 0"
    msg_body = (
        f"At a floor area of <strong>{area} m²</strong> (x = {x:.1f}), the model estimates a price index of "
        f"<strong>{y:.2f}</strong>. Because the first derivative is positive (<strong>y' = {dy_dx:+.2f}</strong>), "
        f"adding another <strong>10 m²</strong> increases the index by approximately <strong>{dy_dx:.2f} units</strong> "
        f"(about <strong>{per_m2:+.3f} units per m²</strong>), with growth slowing as floor area approaches the "
        f"stationary maximum at <strong>120 m²</strong>."
    )
elif dy_dx < 0:
    status_label = "DECREASING RATE OF CHANGE  •  y'(x) < 0"
    msg_body = (
        f"At a floor area of <strong>{area} m²</strong> (x = {x:.1f}), the estimated price index is "
        f"<strong>{y:.2f}</strong>. Because this exceeds the stationary point at <strong>120 m²</strong>, "
        f"the first derivative is negative (<strong>y' = {dy_dx:+.2f}</strong>), meaning each extra <strong>10 m²</strong> "
        f"lowers the model index by <strong>{abs(dy_dx):.2f} units</strong>—showing why quadratic curves cannot be "
        f"extended indefinitely as a real-world price trend."
    )
else:
    status_label = "STATIONARY MAXIMUM  •  y'(x) = 0"
    msg_body = (
        f"At <strong>120 m²</strong> (x = 12), the derivative equals zero (<strong>y' = 0.00</strong>), marking the "
        f"stationary point where the model reaches its maximum index of <strong>112.00</strong> and transitions from "
        f"increasing to decreasing behavior."
    )

st.markdown(f"""
<div class="decision-card">
    <div style="color:#5EEAD4; font-family:'IBM Plex Mono',monospace; font-weight:700; font-size:12px; letter-spacing:1.3px; margin-bottom:8px;">{status_label}</div>
    <div style="color:#F8FAFC; font-size:15.5px; line-height:1.75;">{msg_body}</div>
</div>

<div class="scope-note">
    <strong>Model Scope &amp; Market Warning:</strong> Values come from a simplified simulated quadratic model and are not actual market prices.
    Real property prices depend on <strong>location, building condition, neighborhood demand, legal status, and broader market factors</strong>.
</div>
""", unsafe_allow_html=True)

# ==================================================
# 11. SECTION 06: SAMPLE DATA TABLE
# ==================================================
st.markdown(f"""
<div class="sec-row">
    {sculpted_icon("grid", "mint", "md")}
    <div>
        <span class="sec-tag">06 / Sample Data</span>
        <h2 class="sec-h2">Model Evaluation at x = 2, 4, 6, 8, 10, 12, 14, 16</h2>
    </div>
</div>
""", unsafe_allow_html=True)

xs = np.array([2, 4, 6, 8, 10, 12, 14, 16])
areas = xs * 10
ys = -0.5 * (xs ** 2) + 12 * xs + 40
dys = -xs + 12
states = [
    "Increasing (y' > 0)" if d > 0 else ("Decreasing (y' < 0)" if d < 0 else "Stationary Maximum (y' = 0)")
    for d in dys
]

df_sample = pd.DataFrame({
    "x (units of 10 m²)": xs,
    "Floor Area (m²)": areas,
    "Price Index y": np.round(ys, 2),
    "First Derivative y'": [f"{d:+.2f}" for d in dys],
    "Behavior": states
})

st.dataframe(df_sample, use_container_width=True, hide_index=True)

# ==================================================
# 12. SECTION 07: FULL CALCULUS DERIVATION & DETAILED RATIONALE
# ==================================================
st.markdown(f"""
<div class="sec-row">
    {sculpted_icon("note", "silver", "md")}
    <div>
        <span class="sec-tag">07 / Calculus Derivation &amp; Engineering Rationale</span>
        <h2 class="sec-h2">Step-by-Step Proofs, Domain Limits &amp; Detailed Design Choices</h2>
    </div>
</div>
""", unsafe_allow_html=True)

with st.expander("View Full Calculus Steps, Domain Limits & Detailed Explanation of Every Choice", expanded=True):
    c_left, c_right = st.columns(2)

    with c_left:
        st.markdown("#### 1. First Derivative &amp; Rate at Selected Input")
        st.latex(r"y(x) = -0.5x^2 + 12x + 40")
        st.latex(r"y'(x) = \frac{d}{dx}(-0.5x^2) + \frac{d}{dx}(12x) + \frac{d}{dx}(40) = -x + 12")
        st.markdown(f"At the selected input **$x = {x:.2f}$** (${area}\\text{{ m}}^2$):")
        st.latex(rf"y'({x:.2f}) = -({x:.2f}) + 12 = {dy_dx:+.2f}\text{{ per }}10\text{{ m}}^2")

        st.markdown("#### 2. Stationary Point &amp; Second-Derivative Test")
        st.latex(r"y'(x) = 0 \implies -x + 12 = 0 \implies x^* = 12 \quad (120\text{ m}^2)")
        st.latex(r"y''(x) = \frac{d}{dx}(-x + 12) = -1 < 0")
        st.markdown("Since $y''(12) = -1 < 0$ everywhere, the parabola is strictly concave down and $(12, 112)$ is a **Global Maximum**.")
        st.latex(r"y(12) = -0.5(12)^2 + 12(12) + 40 = -72 + 144 + 40 = 112")

    with c_right:
        st.markdown("#### 3. Why a Quadratic Model Must Stay Within a Limited Range")
        st.markdown("""
        * **Downward Turn After Peak ($x > 12$):** Because $y'(x) = -x + 12$ becomes negative beyond $120\\text{ m}^2$, the curve models falling index values past the stationary maximum.
        * **Unrealistic Negative Index Root:** Solving $-0.5x^2 + 12x + 40 = 0$ gives a positive root at $x = 12 + \\sqrt{224} \\approx 26.97$ ($269.7\\text{ m}^2$). Beyond this threshold, $y(x) < 0$, which is meaningless for a price index.
        * **Baseline Intercept at $x = 0$:** At $x = 0$, $y(0) = 40$ acts purely as a mathematical intercept rather than a physical price at zero floor area.
        """)

    st.markdown("---")
    st.markdown("#### 4. Why Each Detail Was Built This Way (Full Defense Rationale)")
    st.markdown("""
    * **Scaling `area / 10`:** Allows the user to pick floor area naturally in square meters ($\\text{m}^2$) while evaluating the exact variable $x$ defined in units of $10\\text{ m}^2$.
    * **Tangent Line on the Plot:** Connects calculus visually to geometry—showing that $y'(x)$ equals the slope of the tangent line at the chosen floor area and flattens to zero at $120\\text{ m}^2$.
    * **Sample Table ($x = 2, 4, 6, 8, 10, 12, 14, 16$):** Directly verifies every required sample point alongside its derivative and monotonicity state.
    * **Emerald & Champagne Gold Theme + Sculpted Icons:** Keeps visual contrast high and calm on the eyes without harsh red/terracotta tones, while preserving complete academic rigor.
    """)

# ==================================================
# 13. FOOTER
# ==================================================
st.markdown("""
<div class="foot-note">
    <strong>Horus University • Faculty of Artificial Intelligence</strong> — Calculus Level One (Project 2)<br>
    Prepared by <strong>Mariam Essam Abd Al Aty</strong> • ID: <strong>8261128</strong>
</div>
""", unsafe_allow_html=True)