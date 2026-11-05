import os
import streamlit as st
import pandas as pd
import altair as alt

# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="EconoCausal | Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 2. DESIGN TOKENS AND STYLING
# ============================================================

PLUM = "#352640"
PLUM_SOFT = "#49345F"
TEAL = "#008F83"
TEAL_DARK = "#087F75"
CORAL = "#D66A50"
SAND = "#E5E0D8"
INK = "#38334A"
MUTED = "#5B5266"

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');

    :root {
        --ec-bg: #F7F4EE;
        --ec-card: #FFFFFF;
        --ec-ink: #38334A;
        --ec-muted: #5B5266;
        --ec-plum: #352640;
        --ec-teal: #008F83;
        --ec-coral: #D66A50;
        --ec-border: #E7DED2;
    }

    /* ---------- Base ---------- */
    .stApp { background-color: var(--ec-bg) !important; }

    .stApp p, .stApp li, .stApp label, .stApp input, .stApp button,
    .stApp [data-baseweb="select"] div, .stApp .stCaption,
    .ec-table, .ec-card, .callout, .kpi-sub, .bar-meta {
        font-family: 'DM Sans', 'Segoe UI', Arial, sans-serif;
    }

    .stApp h1, .stApp h2, .stApp h3, .stApp h4,
    .hero-title, .sec-title, .sub-head, .kpi-value, .card-title {
        font-family: 'Manrope', 'DM Sans', 'Segoe UI', Arial, sans-serif;
    }

    /* Remove Streamlit chrome that clutters a finished dashboard */
    [data-testid="stToolbar"], [data-testid="stDecoration"],
    #MainMenu, footer { display: none !important; }
    header[data-testid="stHeader"] { background: transparent !important; }

    .block-container {
        padding-top: 2.2rem !important;
        padding-bottom: 2.5rem !important;
        max-width: 1500px;
    }

    .block-container p, .block-container li {
        color: var(--ec-ink);
        font-size: 16.5px;
        line-height: 1.65;
    }

    [data-testid="stCaptionContainer"] p {
        color: var(--ec-muted) !important;
        font-size: 14.5px !important;
    }

    hr { border-color: #DDD3C6 !important; margin: 1.8rem 0 !important; }

    /* ---------- Sidebar ---------- */
    section[data-testid="stSidebar"] {
        background: #30243F !important;
        min-width: 270px;
    }
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] .stMarkdown {
        color: #F4EFF8 !important;
    }
    .brand-name {
        font-family: 'Manrope', sans-serif;
        font-size: 1.55rem; font-weight: 800; color: #FFFFFF;
        letter-spacing: -0.3px; line-height: 1.2;
    }
    .brand-tag { color: #CDBFDB; font-size: 0.9rem; margin-top: 2px; }

    section[data-testid="stSidebar"] [data-testid="stRadio"] label {
        width: 100%;
        padding: 0.62rem 0.9rem !important;
        border-radius: 8px;
        margin-bottom: 2px;
        transition: background 0.15s ease;
    }
    section[data-testid="stSidebar"] [data-testid="stRadio"] label > div:first-child {
        display: none !important;
    }
    section[data-testid="stSidebar"] [data-testid="stRadio"] label p {
        font-size: 16px !important; font-weight: 500 !important;
    }
    section[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
        background: rgba(255, 255, 255, 0.08);
    }
    section[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {
        background: rgba(255, 255, 255, 0.15);
        box-shadow: inset 4px 0 0 #3FD0C0;
    }
    section[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) p {
        font-weight: 700 !important;
    }
    .side-note {
        background: rgba(255, 255, 255, 0.08);
        border-radius: 10px;
        padding: 0.85rem 1rem;
        color: #E8DEF1;
        font-size: 0.9rem;
        line-height: 1.55;
    }

    /* ---------- Hero ---------- */
    .hero {
        background: #352640;
        border-radius: 18px;
        padding: 2rem 2.4rem 1.9rem 2.4rem;
        margin-bottom: 1.8rem;
        border-bottom: 5px solid #008F83;
    }
    .hero-title {
        font-size: 3rem; font-weight: 800; color: #FFFFFF;
        letter-spacing: -1px; line-height: 1.15; margin: 0;
    }
    .hero-sub {
        color: #D9CCE6; font-size: 1.15rem; line-height: 1.55;
        margin: 0.5rem 0 0 0; max-width: 780px;
    }
    .hero-facts {
        color: #8FE3D8; font-size: 0.98rem; font-weight: 600;
        margin-top: 1.1rem;
    }

    /* ---------- Headings ---------- */
    .sec-title {
        font-size: 1.9rem; font-weight: 800; color: var(--ec-plum);
        letter-spacing: -0.4px; margin: 0.2rem 0 0.2rem 0;
    }
    .sec-intro {
        color: var(--ec-muted); font-size: 1.05rem; margin: 0 0 1.3rem 0;
    }
    .sub-head {
        font-size: 1.28rem; font-weight: 700; color: var(--ec-plum);
        margin: 0.4rem 0 0.8rem 0; padding-left: 0.75rem;
        border-left: 4px solid var(--ec-teal);
    }

    /* ---------- KPI cards ---------- */
    .kpi {
        background: #FFFFFF;
        border: 1px solid var(--ec-border);
        border-left: 6px solid var(--accent, #008F83);
        border-radius: 12px;
        padding: 1.05rem 1.25rem 1.1rem 1.2rem;
        box-shadow: 0 1px 3px rgba(48, 36, 63, 0.06);
        height: 100%;
    }
    .kpi-label { font-size: 0.97rem; font-weight: 600; color: var(--ec-muted); }
    .kpi-value {
        font-size: 2.05rem; font-weight: 800; color: var(--ec-plum);
        letter-spacing: -0.6px; line-height: 1.25; margin-top: 0.15rem;
    }
    .kpi-sub { font-size: 0.9rem; color: var(--ec-muted); margin-top: 0.2rem; }

    /* ---------- Callouts ---------- */
    .callout {
        border-radius: 10px;
        padding: 1rem 1.25rem;
        font-size: 16.5px;
        line-height: 1.65;
        margin: 0.7rem 0 1.2rem 0;
    }
    .callout.info { background: #E6F3F0; border-left: 5px solid #008F83; color: #174B45; }
    .callout.warm { background: #FBEDE7; border-left: 5px solid #D66A50; color: #5E3224; }
    .callout.plain { background: #EFE9F3; border-left: 5px solid #49345F; color: #352640; }
    .callout strong { font-weight: 700; }

    /* ---------- Tables ---------- */
    .ec-table {
        width: 100%;
        border-collapse: separate; border-spacing: 0;
        background: #FFFFFF;
        border: 1px solid var(--ec-border);
        border-radius: 12px; overflow: hidden;
        font-size: 15.5px;
    }
    .ec-table th {
        background: #EFE9F3; color: #352640;
        text-align: left; font-weight: 700;
        padding: 0.8rem 1.05rem; font-size: 15px;
        border-bottom: 1px solid var(--ec-border);
    }
    .ec-table td {
        padding: 0.78rem 1.05rem; color: #38334A;
        border-bottom: 1px solid #F0EAE0;
    }
    .ec-table tr:last-child td { border-bottom: none; }
    .ec-table td:first-child { font-weight: 600; color: #352640; }
    .ec-table th.num, .ec-table td.num {
        text-align: right; font-variant-numeric: tabular-nums;
    }
    .ec-table tbody tr:hover td { background: #FAF7F2; }

    /* ---------- Strategy cards ---------- */
    .ec-card {
        background: #FFFFFF;
        border: 1px solid var(--ec-border);
        border-top: 6px solid var(--accent, #008F83);
        border-radius: 12px;
        padding: 1.3rem 1.5rem 1.2rem 1.5rem;
        height: 100%;
        box-shadow: 0 1px 3px rgba(48, 36, 63, 0.06);
    }
    .card-title {
        font-size: 1.35rem; font-weight: 800; color: var(--ec-plum);
        margin: 0 0 0.1rem 0;
    }
    .card-badge {
        display: inline-block; font-size: 0.85rem; font-weight: 700;
        color: #FFFFFF; background: var(--accent, #008F83);
        border-radius: 6px; padding: 2px 10px; margin: 0.3rem 0 0.8rem 0;
    }
    .card-row {
        display: flex; justify-content: space-between;
        padding: 0.5rem 0; border-bottom: 1px solid #F0EAE0;
        font-size: 16px; color: var(--ec-ink);
    }
    .card-row b { color: var(--ec-plum); font-weight: 700; }
    .ec-card ul { margin: 0.9rem 0 0 0; padding-left: 1.15rem; }
    .ec-card li { font-size: 15.5px !important; margin-bottom: 0.25rem; }

    /* ---------- Budget bar ---------- */
    .bar-track {
        height: 18px; background: #E5E0D8; border-radius: 999px;
        overflow: hidden; margin-top: 0.4rem;
    }
    .bar-fill { height: 100%; background: #49345F; border-radius: 999px; }
    .bar-meta {
        display: flex; justify-content: space-between;
        font-size: 0.95rem; color: var(--ec-muted); margin-top: 0.5rem;
    }

    /* ---------- Charts and inputs ---------- */
    [data-testid="stVegaLiteChart"], [data-testid="stArrowVegaLiteChart"] {
        background: #FFFFFF;
        border: 1px solid var(--ec-border);
        border-radius: 12px;
        padding: 12px 14px;
    }
    div[data-testid="stDataFrame"] {
        border: 1px solid var(--ec-border) !important;
        border-radius: 12px !important;
        overflow: hidden;
    }
    [data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        border-color: #CFC6BA !important;
        border-radius: 8px !important;
    }
    div[data-testid="stTextInput"] input,
    div[data-testid="stNumberInput"] input {
        color: #30243B !important; background: #FFFFFF !important;
    }
    .stButton > button, .stDownloadButton > button {
        background-color: #008F83 !important; color: #FFFFFF !important;
        border-radius: 8px !important; border: none !important;
        font-weight: 600 !important; padding: 0.6rem 1.2rem !important;
    }
    .stButton > button:hover, .stDownloadButton > button:hover {
        background-color: #00776D !important; color: #FFFFFF !important;
    }
    .stDownloadButton > button p { color: #FFFFFF !important; }

    .page-footer {
        color: #7A7184; font-size: 0.9rem; text-align: center;
        padding: 0.4rem 0 0 0;
    }

    @media (max-width: 768px) {
        .hero { padding: 1.4rem 1.3rem; }
        .hero-title { font-size: 2.1rem; }
        .sec-title { font-size: 1.5rem; }
        .kpi-value { font-size: 1.7rem; }
    }
</style>
""", unsafe_allow_html=True)


# Consistent chart theme
def econocausal_altair_theme():
    return {
        "config": {
            "background": "#FFFFFF",
            "font": "DM Sans, Arial, sans-serif",
            "axis": {
                "labelColor": INK,
                "titleColor": "#30243F",
                "gridColor": "#ECE7DF",
                "domainColor": "#A69D91",
                "labelFontSize": 14,
                "titleFontSize": 14,
                "titleFontWeight": 600,
                "labelLimit": 300
            },
            "legend": {
                "labelColor": INK,
                "titleColor": "#30243F",
                "labelFontSize": 13,
                "titleFontSize": 13,
                "labelLimit": 320
            },
            "title": {"color": "#30243F", "fontSize": 18, "anchor": "start"},
            "view": {"stroke": "transparent"}
        }
    }


alt.themes.register("econocausal", econocausal_altair_theme)
alt.themes.enable("econocausal")

# ============================================================
# 3. LOAD DATA
# ============================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "notebooks", "dashboard_data")

REQUIRED_FILES = [
    "moderate_recommendations.csv",
    "high_recommendations.csv",
    "optimization_summary.csv",
    "moderate_candidates.csv",
    "high_candidates.csv"
]

missing_files = [
    filename for filename in REQUIRED_FILES
    if not os.path.exists(os.path.join(DATA_DIR, filename))
]

if missing_files:
    st.error("Some dashboard data files could not be found.")
    st.write("Expected folder:", DATA_DIR)
    st.write("Missing files:")
    for filename in missing_files:
        st.write(f"- {filename}")
    st.info(
        "Keep the five exported CSV files inside "
        "`EconoCausal/notebooks/dashboard_data/`."
    )
    st.stop()


@st.cache_data
def load_data(data_dir):
    moderate_rec = pd.read_csv(
        os.path.join(data_dir, "moderate_recommendations.csv")
    )
    high_rec = pd.read_csv(
        os.path.join(data_dir, "high_recommendations.csv")
    )
    summary = pd.read_csv(
        os.path.join(data_dir, "optimization_summary.csv")
    )
    moderate_cand = pd.read_csv(
        os.path.join(data_dir, "moderate_candidates.csv")
    )
    high_cand = pd.read_csv(
        os.path.join(data_dir, "high_candidates.csv")
    )
    return moderate_rec, high_rec, summary, moderate_cand, high_cand


(
    moderate_recommendations,
    high_recommendations,
    optimization_summary,
    moderate_candidates,
    high_candidates
) = load_data(DATA_DIR)

# ============================================================
# 4. PROJECT RESULTS AND HELPER FUNCTIONS
# ============================================================

# Campaign budget was entered in INR. The optimization notebook
# converted it to GBP for the historical basket-cost calculation.
BUDGET_INR = 10000
BUDGET_GBP = 78.46

MODERATE_RESPONSE = 79065.52
HIGH_RESPONSE = 18590.97

MODERATE_ATE = 54.4255
HIGH_ATE = 54.5669

MODERATE_CI = (48.3325, 60.5185)
HIGH_CI = (16.6642, 92.4695)

MODERATE_WINSORIZED = 35.957
HIGH_WINSORIZED = 14.393

SELECTED = "Selected"
NOT_SELECTED = "Eligible - Not Selected Within Budget"
STATUS_SHORT = {SELECTED: "Selected", NOT_SELECTED: "Not selected (budget)"}

CURRENCY_NOTE = (
    "The campaign budget is <strong>₹10,000</strong>. The optimization uses "
    "its converted GBP equivalent (<strong>£78.46</strong>), so estimated "
    "discount costs and remaining balances are shown in GBP."
)

STRATEGY_COLORS = {"Moderate Discount": TEAL_DARK, "High Discount": CORAL}
STRATEGY_ORDER = ["Moderate Discount", "High Discount"]


def safe_sum(data, column):
    """Return a numeric column sum, or zero if the column is unavailable."""
    if column not in data.columns:
        return 0.0
    return float(pd.to_numeric(data[column], errors="coerce").fillna(0).sum())


def safe_mean(data, column):
    """Return a numeric column mean, or None if unavailable."""
    if column not in data.columns:
        return None
    values = pd.to_numeric(data[column], errors="coerce").dropna()
    return float(values.mean()) if len(values) else None


def add_selection_status(candidates, selected):
    """Flag candidate customer-product pairs found in the selected file."""
    candidates = candidates.copy()

    required_pair_columns = {"Customer ID", "StockCode"}
    if not required_pair_columns.issubset(candidates.columns):
        st.error(
            "Candidate CSV must contain 'Customer ID' and 'StockCode' columns."
        )
        st.stop()

    if not required_pair_columns.issubset(selected.columns):
        st.error(
            "Recommendation CSV must contain 'Customer ID' and 'StockCode' columns."
        )
        st.stop()

    selected_pairs = set(
        zip(
            selected["Customer ID"].astype(str),
            selected["StockCode"].astype(str)
        )
    )

    candidate_pairs = list(
        zip(
            candidates["Customer ID"].astype(str),
            candidates["StockCode"].astype(str)
        )
    )

    candidates["Selection Status"] = [
        SELECTED if pair in selected_pairs else NOT_SELECTED
        for pair in candidate_pairs
    ]
    return candidates


moderate_analysis = add_selection_status(
    moderate_candidates, moderate_recommendations
)
high_analysis = add_selection_status(
    high_candidates, high_recommendations
)

moderate_count = len(moderate_recommendations)
high_count = len(high_recommendations)
moderate_spend = safe_sum(
    moderate_recommendations, "Estimated_Discount_Cost_GBP"
)
high_spend = safe_sum(
    high_recommendations, "Estimated_Discount_Cost_GBP"
)
moderate_remaining = max(0.0, BUDGET_GBP - moderate_spend)
high_remaining = max(0.0, BUDGET_GBP - high_spend)

# Derived indicators
moderate_per_gbp = MODERATE_RESPONSE / moderate_spend if moderate_spend else 0.0
high_per_gbp = HIGH_RESPONSE / high_spend if high_spend else 0.0
moderate_retention = MODERATE_WINSORIZED / MODERATE_ATE * 100
high_retention = HIGH_WINSORIZED / HIGH_ATE * 100
moderate_ci_width = MODERATE_CI[1] - MODERATE_CI[0]
high_ci_width = HIGH_CI[1] - HIGH_CI[0]
reach_ratio = moderate_count / high_count if high_count else 0.0
efficiency_ratio = moderate_per_gbp / high_per_gbp if high_per_gbp else 0.0


# ---------- UI helpers ----------

def kpi(label, value, sub="", accent=TEAL):
    sub_html = f'<div class="kpi-sub">{sub}</div>' if sub else ""
    return (
        f'<div class="kpi" style="--accent:{accent}">'
        f'<div class="kpi-label">{label}</div>'
        f'<div class="kpi-value">{value}</div>{sub_html}</div>'
    )


def kpi_row(items):
    """items: list of (label, value, sub, accent) tuples; sub/accent optional."""
    columns = st.columns(len(items))
    for column, item in zip(columns, items):
        column.markdown(kpi(*item), unsafe_allow_html=True)


def page_header(title, intro):
    st.markdown(
        f'<div class="sec-title">{title}</div>'
        f'<div class="sec-intro">{intro}</div>',
        unsafe_allow_html=True
    )


def sub_head(text):
    st.markdown(f'<div class="sub-head">{text}</div>', unsafe_allow_html=True)


def callout(text, kind="info"):
    st.markdown(
        f'<div class="callout {kind}">{text}</div>',
        unsafe_allow_html=True
    )


def html_table(headers, rows):
    head = ""
    for index, header in enumerate(headers):
        css = "num" if index else ""
        head += f'<th class="{css}">{header}</th>'
    body = ""
    for row in rows:
        cells = ""
        for index, cell in enumerate(row):
            css = "num" if index else ""
            cells += f'<td class="{css}">{cell}</td>'
        body += f"<tr>{cells}</tr>"
    st.markdown(
        f'<table class="ec-table"><thead><tr>{head}</tr></thead>'
        f"<tbody>{body}</tbody></table>",
        unsafe_allow_html=True
    )


def strategy_card(name, accent, rows, bullets, badge=None):
    badge_html = f'<div class="card-badge">{badge}</div>' if badge else ""
    rows_html = "".join(
        f'<div class="card-row"><span>{label}</span><b>{value}</b></div>'
        for label, value in rows
    )
    bullets_html = "".join(f"<li>{text}</li>" for text in bullets)
    return (
        f'<div class="ec-card" style="--accent:{accent}">'
        f'<div class="card-title">{name}</div>{badge_html}'
        f"{rows_html}<ul>{bullets_html}</ul></div>"
    )


def horizontal_bar(data, value_col, title, number_format):
    """Horizontal bar chart with value labels, one colour per strategy."""
    max_value = float(data[value_col].max()) or 1.0
    base = alt.Chart(data).encode(
        y=alt.Y(
            "Strategy:N", title=None, sort=STRATEGY_ORDER,
            axis=alt.Axis(labelLimit=300, labelFontSize=15)
        )
    )
    bars = base.mark_bar(cornerRadiusEnd=8, size=40).encode(
        x=alt.X(
            f"{value_col}:Q", title=title,
            scale=alt.Scale(domain=[0, max_value * 1.22], nice=False),
            axis=alt.Axis(tickCount=5, format="~s")
        ),
        color=alt.Color(
            "Strategy:N",
            scale=alt.Scale(
                domain=STRATEGY_ORDER,
                range=[STRATEGY_COLORS[s] for s in STRATEGY_ORDER]
            ),
            legend=None
        ),
        tooltip=["Strategy:N", alt.Tooltip(f"{value_col}:Q", format=",.2f")]
    )
    labels = base.mark_text(
        align="left", dx=8, fontSize=15, fontWeight="bold", color=PLUM
    ).encode(
        x=f"{value_col}:Q",
        text=alt.Text(f"{value_col}:Q", format=number_format)
    )
    return (bars + labels).properties(height=190)


def fmt_money(value):
    return f"£{value:,.2f}"


# ============================================================
# 5. SIDEBAR NAVIGATION
# ============================================================

NAV_ICONS = {
    "Executive Overview": "🏠",
    "Budget & Strategy": "💷",
    "Discount Recommendations": "🏷️",
    "Candidate Analysis": "🔍",
    "Causal Insights": "📈",
    "Business Insights": "💡"
}

with st.sidebar:
    st.markdown(
        '<div class="brand-name">📊 EconoCausal</div>'
        '<div class="brand-tag">Causal AI for pricing analytics</div>',
        unsafe_allow_html=True
    )
    st.divider()

    page = st.radio(
        "Navigate",
        list(NAV_ICONS.keys()),
        format_func=lambda name: f"{NAV_ICONS[name]}  {name}",
        label_visibility="collapsed"
    )

    st.divider()
    st.markdown(
        '<div class="side-note"><strong>Method</strong><br>'
        'Double Machine Learning with budget-constrained selective '
        'discount optimization.</div>',
        unsafe_allow_html=True
    )

# ============================================================
# 6. COMMON HEADER
# ============================================================

st.markdown(
    '<div class="hero">'
    '<div class="hero-title">EconoCausal</div>'
    '<div class="hero-sub">Selective discount optimization using Double '
    'Machine Learning: which customers should get a discount, and how much '
    'can a fixed budget achieve?</div>'
    f'<div class="hero-facts">Campaign budget ₹{BUDGET_INR:,.0f} &nbsp;|&nbsp; '
    'Two strategies compared &nbsp;|&nbsp; Outcome measured: purchase quantity</div>'
    '</div>',
    unsafe_allow_html=True
)

# ============================================================
# PAGE 1: EXECUTIVE OVERVIEW
# ============================================================

if page == "Executive Overview":

    page_header(
        "Executive Overview",
        "A high-level view of the selective discount optimization results."
    )

    kpi_row([
        ("Moderate discount selections", f"{moderate_count:,}",
         "Customer-product pairs", TEAL),
        ("High discount selections", f"{high_count:,}",
         "Customer-product pairs", CORAL),
        ("Total strategy selections", f"{moderate_count + high_count:,}",
         "Counted separately per strategy", PLUM_SOFT),
        ("Campaign budget", f"₹{BUDGET_INR:,.0f}",
         f"Optimized as £{BUDGET_GBP:,.2f}", TEAL_DARK),
    ])

    st.caption(
        "Selections are counted separately. A customer-product pair may "
        "appear in both strategy shortlists."
    )

    callout(
        f"<strong>Headline:</strong> both strategies use almost the whole "
        f"budget, but the moderate discount reaches {reach_ratio:.1f}x as many "
        f"customer-product pairs and delivers about {efficiency_ratio:.1f}x the "
        f"estimated quantity response per £1 spent "
        f"({moderate_per_gbp:,.0f} vs {high_per_gbp:,.0f}).",
        "info"
    )

    st.divider()
    sub_head("Candidate selection")

    selected_strategy = st.selectbox(
        "Choose discount strategy",
        STRATEGY_ORDER,
        key="overview_strategy"
    )

    candidate_data = (
        moderate_analysis
        if selected_strategy == "Moderate Discount"
        else high_analysis
    )

    selected_n = int((candidate_data["Selection Status"] == SELECTED).sum())
    total_n = len(candidate_data)
    not_selected_n = total_n - selected_n
    selected_pct = selected_n / total_n * 100 if total_n else 0.0

    donut_data = pd.DataFrame({
        "Status": [STATUS_SHORT[SELECTED], STATUS_SHORT[NOT_SELECTED]],
        "Count": [selected_n, not_selected_n]
    })

    arc = (
        alt.Chart(donut_data)
        .mark_arc(innerRadius=88, outerRadius=140, cornerRadius=4, padAngle=0.015)
        .encode(
            theta=alt.Theta("Count:Q", stack=True),
            color=alt.Color(
                "Status:N",
                scale=alt.Scale(
                    domain=list(STATUS_SHORT.values()),
                    range=[TEAL_DARK, SAND]
                ),
                legend=alt.Legend(
                    title=None, orient="bottom", direction="horizontal",
                    symbolSize=140
                )
            ),
            tooltip=[alt.Tooltip("Status:N"), alt.Tooltip("Count:Q", format=",")]
        )
    )
    centre_value = (
        alt.Chart(pd.DataFrame({"t": [f"{selected_pct:.1f}%"]}))
        .mark_text(fontSize=34, fontWeight="bold", color=PLUM, dy=-6)
        .encode(text="t:N")
    )
    centre_label = (
        alt.Chart(pd.DataFrame({"t": ["selected"]}))
        .mark_text(fontSize=14, color=MUTED, dy=22)
        .encode(text="t:N")
    )

    left, right = st.columns([1.1, 1])
    with left:
        st.altair_chart(
            (arc + centre_value + centre_label).properties(height=350),
            use_container_width=True
        )
    with right:
        kpi_row([("Eligible candidates", f"{total_n:,}", "", PLUM_SOFT)])
        st.write("")
        kpi_row([("Selected within budget", f"{selected_n:,}",
                  f"{selected_pct:.1f}% of eligible pairs", TEAL_DARK)])
        st.write("")
        kpi_row([("Not selected (budget)", f"{not_selected_n:,}",
                  "Eligible, but outside this optimization run", CORAL)])

    st.divider()
    sub_head("Strategy snapshot")

    html_table(
        ["Strategy", "Selected pairs", "Budget used", "Estimated quantity response",
         "Response per £1"],
        [
            ["Moderate Discount", f"{moderate_count:,}", fmt_money(moderate_spend),
             f"{MODERATE_RESPONSE:,.2f}", f"{moderate_per_gbp:,.0f}"],
            ["High Discount", f"{high_count:,}", fmt_money(high_spend),
             f"{HIGH_RESPONSE:,.2f}", f"{high_per_gbp:,.0f}"],
        ]
    )
    st.caption(CURRENCY_NOTE.replace("<strong>", "").replace("</strong>", ""))

# ============================================================
# PAGE 2: BUDGET AND STRATEGY
# ============================================================

elif page == "Budget & Strategy":

    page_header(
        "Budget & Strategy",
        "Estimated campaign spending, budget utilization and the two "
        "alternative discount strategies."
    )

    strategy = st.selectbox(
        "Select strategy for budget breakdown",
        STRATEGY_ORDER,
        key="budget_strategy"
    )

    if strategy == "Moderate Discount":
        spend, remaining = moderate_spend, moderate_remaining
    else:
        spend, remaining = high_spend, high_remaining

    utilization = (spend / BUDGET_GBP * 100) if BUDGET_GBP else 0.0

    kpi_row([
        ("Estimated budget used", fmt_money(spend),
         f"of {fmt_money(BUDGET_GBP)}", PLUM_SOFT),
        ("Estimated budget remaining", fmt_money(remaining), "", TEAL),
        ("Budget utilization", f"{utilization:.2f}%", "", TEAL_DARK),
    ])

    callout(CURRENCY_NOTE, "info")

    sub_head("Budget allocation")
    bar_width = min(max(utilization, 0.0), 100.0)
    st.markdown(
        f'<div class="bar-track"><div class="bar-fill" style="width:{bar_width:.2f}%"></div></div>'
        f'<div class="bar-meta"><span>Used: {fmt_money(spend)}</span>'
        f"<span>Remaining: {fmt_money(remaining)}</span>"
        f"<span>Total: {fmt_money(BUDGET_GBP)}</span></div>",
        unsafe_allow_html=True
    )

    st.divider()
    sub_head("Estimated quantity response")

    response_data = pd.DataFrame({
        "Strategy": STRATEGY_ORDER,
        "Response": [MODERATE_RESPONSE, HIGH_RESPONSE],
        "PerGBP": [moderate_per_gbp, high_per_gbp]
    })

    chart_left, chart_right = st.columns(2)
    with chart_left:
        st.markdown("**Total response**")
        st.altair_chart(
            horizontal_bar(response_data, "Response",
                           "Estimated quantity response", ",.0f"),
            use_container_width=True
        )
    with chart_right:
        st.markdown("**Response per £1 of discount budget**")
        st.altair_chart(
            horizontal_bar(response_data, "PerGBP",
                           "Response per £1", ",.0f"),
            use_container_width=True
        )

    st.caption(
        "These are model-estimated quantity response values from the "
        "budget-constrained scenarios, not actual sales or profit."
    )

    st.divider()
    sub_head("Strategy comparison")

    html_table(
        ["Metric", "Moderate Discount", "High Discount"],
        [
            ["Selected customer-product pairs",
             f"{moderate_count:,}", f"{high_count:,}"],
            ["Estimated budget used (£)",
             f"{moderate_spend:,.2f}", f"{high_spend:,.2f}"],
            ["Estimated budget remaining (£)",
             f"{moderate_remaining:,.2f}", f"{high_remaining:,.2f}"],
            ["Budget utilization (%)",
             f"{moderate_spend / BUDGET_GBP * 100:.2f}",
             f"{high_spend / BUDGET_GBP * 100:.2f}"],
            ["Estimated quantity response",
             f"{MODERATE_RESPONSE:,.2f}", f"{HIGH_RESPONSE:,.2f}"],
            ["Response per £1",
             f"{moderate_per_gbp:,.0f}", f"{high_per_gbp:,.0f}"],
        ]
    )

# ============================================================
# PAGE 3: DISCOUNT RECOMMENDATIONS
# ============================================================

elif page == "Discount Recommendations":

    page_header(
        "Discount Recommendations",
        "Search, inspect and download the customer-product pairs selected "
        "by the budget-constrained optimization model."
    )

    strategy = st.selectbox(
        "Choose discount strategy",
        STRATEGY_ORDER,
        key="recommendation_strategy"
    )

    if strategy == "Moderate Discount":
        data = moderate_recommendations.copy()
        strategy_name = "moderate"
    else:
        data = high_recommendations.copy()
        strategy_name = "high"

    average_cate = safe_mean(data, "Estimated_CATE")
    average_discount = safe_mean(data, "Discount_Percentage")
    total_cost = safe_sum(data, "Estimated_Discount_Cost_GBP")

    kpi_row([
        ("Selected pairs", f"{len(data):,}", "", TEAL),
        ("Average estimated CATE",
         f"{average_cate:,.2f}" if average_cate is not None else "n/a",
         "Quantity change per pair", PLUM_SOFT),
        ("Average discount",
         f"{average_discount:,.1f}%" if average_discount is not None else "n/a",
         "", CORAL),
        ("Total estimated cost", fmt_money(total_cost), "", TEAL_DARK),
    ])

    if "Estimated_CATE" in data.columns:
        st.divider()
        sub_head("Distribution of estimated effects")
        cate_values = pd.DataFrame({
            "Estimated_CATE": pd.to_numeric(
                data["Estimated_CATE"], errors="coerce"
            ).dropna()
        })
        histogram = (
            alt.Chart(cate_values)
            .mark_bar(
                color=TEAL_DARK, cornerRadiusTopLeft=3, cornerRadiusTopRight=3
            )
            .encode(
                x=alt.X(
                    "Estimated_CATE:Q",
                    bin=alt.Bin(maxbins=30),
                    title="Estimated CATE"
                ),
                y=alt.Y("count():Q", title="Number of pairs"),
                tooltip=[alt.Tooltip("count():Q", title="Pairs")]
            )
            .properties(height=240)
        )
        st.altair_chart(histogram, use_container_width=True)

    st.divider()
    sub_head("Search and filter")

    f1, f2, f3 = st.columns([1, 1, 1])
    with f1:
        customer_search = st.text_input(
            "Search Customer ID",
            placeholder="Enter customer ID",
            key="rec_customer_search"
        )
    with f2:
        product_search = st.text_input(
            "Search Product Code",
            placeholder="Enter stock code",
            key="rec_product_search"
        )
    with f3:
        min_cate = st.number_input(
            "Minimum estimated CATE",
            min_value=0.0,
            value=0.0,
            step=1.0,
            key="rec_min_cate"
        )

    filtered_data = data.copy()

    if customer_search.strip() and "Customer ID" in filtered_data.columns:
        filtered_data = filtered_data[
            filtered_data["Customer ID"].astype(str).str.contains(
                customer_search.strip(), case=False, na=False
            )
        ]

    if product_search.strip() and "StockCode" in filtered_data.columns:
        filtered_data = filtered_data[
            filtered_data["StockCode"].astype(str).str.contains(
                product_search.strip(), case=False, na=False
            )
        ]

    if "Estimated_CATE" in filtered_data.columns:
        filtered_data["Estimated_CATE"] = pd.to_numeric(
            filtered_data["Estimated_CATE"], errors="coerce"
        )
        filtered_data = filtered_data[
            filtered_data["Estimated_CATE"].fillna(float("-inf")) >= min_cate
        ]

    st.write(f"Showing **{len(filtered_data):,}** of {len(data):,} records.")

    preferred_columns = [
        "Customer ID",
        "StockCode",
        "previous_price",
        "previous_quantity",
        "Estimated_CATE",
        "Discount_Percentage",
        "Estimated_Discount_Cost_GBP"
    ]
    display_columns = [
        column for column in preferred_columns if column in filtered_data.columns
    ]

    st.dataframe(
        filtered_data[display_columns],
        hide_index=True,
        use_container_width=True,
        height=520,
        column_config={
            "previous_price": st.column_config.NumberColumn(
                "Previous price", format="%.3f"
            ),
            "previous_quantity": st.column_config.NumberColumn(
                "Previous quantity", format="%d"
            ),
            "Estimated_CATE": st.column_config.NumberColumn(
                "Estimated CATE", format="%.3f"
            ),
            "Discount_Percentage": st.column_config.NumberColumn(
                "Discount (%)", format="%.2f"
            ),
            "Estimated_Discount_Cost_GBP": st.column_config.NumberColumn(
                "Estimated cost (£)", format="£%.3f"
            )
        }
    )

    st.download_button(
        label=f"Download {strategy_name.title()} Recommendations",
        data=filtered_data.to_csv(index=False).encode("utf-8"),
        file_name=f"{strategy_name}_recommendations_filtered.csv",
        mime="text/csv"
    )

    st.caption(
        "Estimated CATE values are model-based treatment-effect estimates; "
        "they are not guaranteed individual customer outcomes."
    )

# ============================================================
# PAGE 4: CANDIDATE ANALYSIS
# ============================================================

elif page == "Candidate Analysis":

    page_header(
        "Candidate Analysis",
        "How the budget optimization selected candidates from each "
        "eligible shortlist."
    )

    strategy = st.selectbox(
        "Choose candidate group",
        STRATEGY_ORDER,
        key="candidate_strategy"
    )

    if strategy == "Moderate Discount":
        data = moderate_analysis.copy()
        filename = "moderate_candidate_analysis.csv"
    else:
        data = high_analysis.copy()
        filename = "high_candidate_analysis.csv"

    selected_data = data[data["Selection Status"] == SELECTED].copy()
    not_selected_data = data[data["Selection Status"] != SELECTED].copy()

    kpi_row([
        ("Eligible candidates", f"{len(data):,}", "", PLUM_SOFT),
        ("Selected", f"{len(selected_data):,}",
         f"{len(selected_data) / len(data) * 100:.1f}% of eligible" if len(data) else "",
         TEAL_DARK),
        ("Not selected (budget)", f"{len(not_selected_data):,}", "", CORAL),
    ])

    st.caption(
        "'Not selected within budget' means the pair was in the eligible "
        "shortlist but was not allocated in this optimization run. It does "
        "not mean the customer should never receive a discount."
    )

    st.divider()
    sub_head("Selection distribution")

    distribution = pd.DataFrame({
        "Status": [STATUS_SHORT[SELECTED], STATUS_SHORT[NOT_SELECTED]],
        "Count": [len(selected_data), len(not_selected_data)]
    })

    base = alt.Chart(distribution).encode(
        y=alt.Y(
            "Status:N", title=None, sort="-x",
            axis=alt.Axis(labelLimit=300, labelFontSize=15)
        )
    )
    bars = base.mark_bar(cornerRadiusEnd=7, size=26).encode(
        x=alt.X("Count:Q", title="Number of candidate pairs"),
        color=alt.Color(
            "Status:N",
            scale=alt.Scale(
                domain=list(STATUS_SHORT.values()),
                range=[TEAL_DARK, SAND]
            ),
            legend=None
        ),
        tooltip=["Status", alt.Tooltip("Count:Q", format=",")]
    )
    labels = base.mark_text(
        align="left", dx=8, fontSize=15, fontWeight="bold", color=PLUM
    ).encode(x="Count:Q", text=alt.Text("Count:Q", format=","))
    st.altair_chart(
        (bars + labels).properties(height=170),
        use_container_width=True
    )

    st.divider()
    sub_head("Explore candidate records")

    status_filter = st.selectbox(
        "Filter by selection status",
        ["All Candidates", SELECTED, NOT_SELECTED],
        key="candidate_status_filter"
    )

    search1, search2 = st.columns(2)
    with search1:
        candidate_customer_search = st.text_input(
            "Search Customer ID",
            placeholder="Enter customer ID",
            key="candidate_customer_search"
        )
    with search2:
        candidate_product_search = st.text_input(
            "Search StockCode",
            placeholder="Enter stock code",
            key="candidate_product_search"
        )

    if status_filter == SELECTED:
        filtered = selected_data.copy()
    elif status_filter == NOT_SELECTED:
        filtered = not_selected_data.copy()
    else:
        filtered = data.copy()

    if candidate_customer_search.strip() and "Customer ID" in filtered.columns:
        filtered = filtered[
            filtered["Customer ID"].astype(str).str.contains(
                candidate_customer_search.strip(), case=False, na=False
            )
        ]

    if candidate_product_search.strip() and "StockCode" in filtered.columns:
        filtered = filtered[
            filtered["StockCode"].astype(str).str.contains(
                candidate_product_search.strip(), case=False, na=False
            )
        ]

    st.write(f"Showing **{len(filtered):,}** of {len(data):,} candidate records.")

    # Put the most useful columns first, keep the rest available.
    lead_columns = [
        c for c in ["Customer ID", "StockCode", "Selection Status"]
        if c in filtered.columns
    ]
    other_columns = [c for c in filtered.columns if c not in lead_columns]
    filtered = filtered[lead_columns + other_columns]

    st.dataframe(
        filtered,
        hide_index=True,
        use_container_width=True,
        height=500
    )

    st.download_button(
        "Download Candidate Analysis",
        data=filtered.to_csv(index=False).encode("utf-8"),
        file_name=filename,
        mime="text/csv"
    )

# ============================================================
# PAGE 5: CAUSAL INSIGHTS
# ============================================================

elif page == "Causal Insights":

    page_header(
        "Causal Impact Analysis",
        "Estimated treatment effects for moderate and high discounts, "
        "including confidence intervals and outlier sensitivity."
    )

    kpi_row([
        ("Moderate discount ATE", f"{MODERATE_ATE:.2f}",
         f"95% CI [{MODERATE_CI[0]:.2f}, {MODERATE_CI[1]:.2f}]", TEAL_DARK),
        ("High discount ATE", f"{HIGH_ATE:.2f}",
         f"95% CI [{HIGH_CI[0]:.2f}, {HIGH_CI[1]:.2f}]", CORAL),
        ("Moderate CI width", f"{moderate_ci_width:.1f}",
         "Narrower: more precise estimate", PLUM_SOFT),
        ("High CI width", f"{high_ci_width:.1f}",
         "Wider: less precise estimate", PLUM_SOFT),
    ])

    st.write("")
    with st.expander("What do ATE and CATE mean?"):
        st.markdown("""
        - **ATE (Average Treatment Effect):** the estimated average effect
          of a discount treatment on the defined outcome for the population
          represented by the analysis.
        - **CATE (Conditional Average Treatment Effect):** an estimated
          treatment effect for a particular customer-product context,
          conditional on the features used by the model.
        - **95% confidence interval:** a range expressing uncertainty around
          the ATE estimate under the model's estimation assumptions.
        - **Winsorized ATE:** the ATE recomputed after capping extreme
          values, used to test how much the result depends on outliers.
        """)
        st.caption(
            "The outcome in this project is quantity change. These values "
            "should not be interpreted as revenue or profit."
        )

    st.divider()
    sub_head("ATE with 95% confidence intervals")

    ci_data = pd.DataFrame({
        "Strategy": STRATEGY_ORDER,
        "ATE": [MODERATE_ATE, HIGH_ATE],
        "Lower": [MODERATE_CI[0], HIGH_CI[0]],
        "Upper": [MODERATE_CI[1], HIGH_CI[1]]
    })

    colour_scale = alt.Scale(
        domain=STRATEGY_ORDER,
        range=[STRATEGY_COLORS[s] for s in STRATEGY_ORDER]
    )

    interval_chart = (
        alt.Chart(ci_data)
        .mark_rule(strokeWidth=8, strokeCap="round")
        .encode(
            x=alt.X(
                "Lower:Q",
                title="Estimated average treatment effect",
                scale=alt.Scale(domain=[10, 98], nice=False),
                axis=alt.Axis(tickCount=8)
            ),
            x2="Upper:Q",
            y=alt.Y(
                "Strategy:N", title=None, sort=STRATEGY_ORDER,
                axis=alt.Axis(labelLimit=300, labelFontSize=15)
            ),
            color=alt.Color("Strategy:N", scale=colour_scale, legend=None),
            tooltip=[
                "Strategy",
                alt.Tooltip("ATE:Q", format=".3f"),
                alt.Tooltip("Lower:Q", format=".3f"),
                alt.Tooltip("Upper:Q", format=".3f")
            ]
        )
    )
    point_chart = (
        alt.Chart(ci_data)
        .mark_point(filled=True, size=200, color=PLUM, opacity=1)
        .encode(
            x="ATE:Q",
            y=alt.Y("Strategy:N", sort=STRATEGY_ORDER),
            tooltip=["Strategy", alt.Tooltip("ATE:Q", format=".3f")]
        )
    )
    st.altair_chart(
        (interval_chart + point_chart).properties(height=200),
        use_container_width=True
    )
    st.caption(
        "The horizontal line is the 95% confidence interval; the dot is the "
        "ATE estimate. The two intervals overlap."
    )

    st.divider()
    sub_head("Original vs. winsorized ATE")

    causal_data = pd.DataFrame({
        "Strategy": STRATEGY_ORDER,
        "Original ATE": [MODERATE_ATE, HIGH_ATE],
        "Winsorized ATE": [MODERATE_WINSORIZED, HIGH_WINSORIZED]
    })

    causal_long = causal_data.melt(
        id_vars="Strategy",
        var_name="Estimate Type",
        value_name="ATE"
    )

    robustness_chart = (
        alt.Chart(causal_long)
        .mark_bar(cornerRadiusEnd=5, height=20)
        .encode(
            x=alt.X(
                "ATE:Q",
                title="Estimated average treatment effect",
                scale=alt.Scale(domain=[0, 65], nice=False),
                axis=alt.Axis(tickCount=6)
            ),
            y=alt.Y(
                "Strategy:N",
                title=None,
                sort=STRATEGY_ORDER,
                axis=alt.Axis(
                    labelFontSize=15, labelLimit=300, labelPadding=12,
                    ticks=False, domain=False
                ),
                scale=alt.Scale(paddingInner=0.35, paddingOuter=0.25)
            ),
            yOffset=alt.YOffset(
                "Estimate Type:N",
                sort=["Original ATE", "Winsorized ATE"]
            ),
            color=alt.Color(
                "Estimate Type:N",
                scale=alt.Scale(
                    domain=["Original ATE", "Winsorized ATE"],
                    range=[PLUM_SOFT, CORAL]
                ),
                legend=alt.Legend(
                    title=None, orient="bottom", direction="horizontal",
                    symbolSize=140
                )
            ),
            tooltip=[
                alt.Tooltip("Strategy:N", title="Discount strategy"),
                alt.Tooltip("Estimate Type:N", title="Estimate"),
                alt.Tooltip("ATE:Q", title="ATE", format=".3f")
            ]
        )
        .properties(height=280)
    )
    st.altair_chart(robustness_chart, use_container_width=True)

    html_table(
        ["Strategy", "Original ATE", "Winsorized ATE", "Effect retained"],
        [
            ["Moderate Discount", f"{MODERATE_ATE:.3f}",
             f"{MODERATE_WINSORIZED:.3f}", f"{moderate_retention:.0f}%"],
            ["High Discount", f"{HIGH_ATE:.3f}",
             f"{HIGH_WINSORIZED:.3f}", f"{high_retention:.0f}%"],
        ]
    )

    callout(
        "<strong>Interpretation:</strong> both strategies have positive "
        "estimated quantity effects. After winsorization the moderate "
        f"estimate keeps about {moderate_retention:.0f}% of its size, while "
        f"the high-discount estimate keeps about {high_retention:.0f}%, "
        "so the high-discount result depends more on extreme observations. "
        "These are observational, model-based estimates, not guaranteed "
        "individual outcomes or realized profit.",
        "info"
    )

# ============================================================
# PAGE 6: BUSINESS INSIGHTS
# ============================================================

elif page == "Business Insights":

    page_header(
        "Business Insights & Recommendations",
        "Business interpretation of the selective discount optimization results."
    )

    sub_head("Strategy findings")
    c1, c2 = st.columns(2)

    with c1:
        st.markdown(
            strategy_card(
                "Moderate Discount", TEAL_DARK,
                [
                    ("Selected pairs", f"{moderate_count:,}"),
                    ("Estimated quantity response", f"{MODERATE_RESPONSE:,.2f}"),
                    ("Winsorized ATE", f"{MODERATE_WINSORIZED:.2f}"),
                ],
                [
                    "More customer-product pairs fit within the budget.",
                    "The winsorized estimate remains positive.",
                    "The estimate is less sensitive to extreme observations "
                    "than the high-discount estimate.",
                ],
                badge="Recommended for pilot"
            ),
            unsafe_allow_html=True
        )

    with c2:
        st.markdown(
            strategy_card(
                "High Discount", CORAL,
                [
                    ("Selected pairs", f"{high_count:,}"),
                    ("Estimated quantity response", f"{HIGH_RESPONSE:,.2f}"),
                    ("Winsorized ATE", f"{HIGH_WINSORIZED:.2f}"),
                ],
                [
                    "Fewer customer-product pairs fit within the same budget.",
                    "The winsorized estimate remains positive.",
                    "The estimate is more sensitive to extreme observations.",
                ]
            ),
            unsafe_allow_html=True
        )

    st.divider()
    sub_head("Why the moderate strategy leads")

    kpi_row([
        ("Customer reach", f"{reach_ratio:.1f}x",
         f"{moderate_count:,} vs {high_count:,} pairs", TEAL_DARK),
        ("Response per £1", f"{efficiency_ratio:.1f}x",
         f"{moderate_per_gbp:,.0f} vs {high_per_gbp:,.0f}", TEAL_DARK),
        ("Effect kept after winsorizing",
         f"{moderate_retention:.0f}% vs {high_retention:.0f}%",
         "Moderate vs high", TEAL_DARK),
    ])

    st.write("")
    callout(
        "<strong>Moderate-discount strategy:</strong> a promising option "
        "for further testing because it selected more customer-product pairs "
        "and showed greater stability in the winsorized analysis.<br><br>"
        "A controlled pilot campaign is recommended before full-scale "
        "implementation.",
        "warm"
    )

    callout(
        "<strong>Read with care:</strong> the original ATEs are nearly "
        f"identical ({MODERATE_ATE:.2f} vs {HIGH_ATE:.2f}) and their "
        "confidence intervals overlap, so the data does not show that one "
        "discount level raises quantity more on average. The case for the "
        "moderate strategy rests on reach, efficiency and robustness, which "
        "is why a pilot comes before a rollout.",
        "plain"
    )

    sub_head("Strategy comparison")

    html_table(
        ["Business metric", "Moderate Discount", "High Discount"],
        [
            ["Selected customer-product pairs",
             f"{moderate_count:,}", f"{high_count:,}"],
            ["Estimated budget used (£)",
             f"{moderate_spend:,.2f}", f"{high_spend:,.2f}"],
            ["Estimated quantity response",
             f"{MODERATE_RESPONSE:,.2f}", f"{HIGH_RESPONSE:,.2f}"],
            ["Original ATE", f"{MODERATE_ATE:.4f}", f"{HIGH_ATE:.4f}"],
            ["Winsorized ATE",
             f"{MODERATE_WINSORIZED:.3f}", f"{HIGH_WINSORIZED:.3f}"],
        ]
    )

    st.write("")
    with st.expander("How should the results be used?"):
        st.markdown("""
        1. Treat the recommendations as a shortlist for further testing,
           not automatic instructions to change customer prices.
        2. Run a controlled pilot with a suitable comparison group.
        3. Track actual quantity, revenue, discount expenditure and profit.
        4. Compare realized outcomes with the model estimates before
           considering wider implementation.
        """)

# ============================================================
# 7. FOOTER
# ============================================================

st.divider()
st.markdown(
    '<div class="page-footer">EconoCausal | Dynamic pricing via Double '
    'Machine Learning | Selective discount optimization dashboard</div>',
    unsafe_allow_html=True
)
