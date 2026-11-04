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
# 2. DESIGN AND FORMATTING
# ============================================================

st.markdown("""
<style>
    /* EconoCausal: warm ivory + deep plum + teal theme */
    :root {
        --ec-bg: #F7F5F0;
        --ec-card: #FFFFFF;
        --ec-ink: #25213B;
        --ec-muted: #514D63;
        --ec-plum: #49345F;
        --ec-teal: #087F75;
        --ec-coral: #D66A50;
        --ec-border: #D8D2C8;
    }

    .stApp {
        background-color: var(--ec-bg) !important;
        color: var(--ec-ink) !important;
        font-size: 18px !important;
    }

    .block-container {
        padding-top: 1.8rem;
        padding-bottom: 3rem;
        max-width: 1750px;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #30243F 0%, #49345F 100%) !important;
        border-right: 1px solid #241B31;
    }
    [data-testid="stSidebar"] * {
        color: #FFFFFF !important;
    }
    [data-testid="stSidebar"] [data-testid="stRadio"] label {
        font-size: 1.05rem !important;
        font-weight: 650 !important;
        padding: 0.32rem 0;
    }

    /* Main headings and text */
    .main-title {
        font-size: 2.7rem !important;
        line-height: 1.2;
        font-weight: 850;
        color: #30243F !important;
        margin: 0 0 0.25rem 0;
        letter-spacing: -0.6px;
    }
    .sub-title {
        color: #514D63 !important;
        font-size: 1.2rem !important;
        margin: 0 0 1.6rem 0;
    }
    .eyebrow {
        color: #087F75 !important;
        font-size: 0.92rem !important;
        font-weight: 850;
        letter-spacing: 1.1px;
        text-transform: uppercase;
        margin-bottom: 0.35rem;
    }
    .section-intro {
        color: #514D63 !important;
        font-size: 1.08rem !important;
        margin: -0.35rem 0 1.1rem 0;
    }
    p, li, label, .stMarkdown, .stText,
    [data-testid="stCaptionContainer"] {
        color: #38334A !important;
        font-size: 1.02rem;
    }
    [data-testid="stCaptionContainer"] p {
        color: #514D63 !important;
        font-size: 0.94rem !important;
    }
    h1, h2, h3, h4 {
        color: #30243F !important;
        font-weight: 750 !important;
    }
    h1 { font-size: 2.35rem !important; }
    h2 { font-size: 1.85rem !important; }
    h3 { font-size: 1.4rem !important; }

    /* KPI cards */
    div[data-testid="stMetric"] {
        background: #FFFFFF !important;
        border: 1px solid #D8D2C8 !important;
        border-top: 4px solid #087F75 !important;
        padding: 19px 21px !important;
        border-radius: 14px !important;
        min-height: 125px;
        box-shadow: 0 2px 8px rgba(48, 36, 63, 0.06);
    }
    div[data-testid="stMetricLabel"],
    div[data-testid="stMetricLabel"] * {
        color: #514D63 !important;
        font-size: 1rem !important;
        font-weight: 700 !important;
    }
    div[data-testid="stMetricValue"],
    div[data-testid="stMetricValue"] * {
        color: #30243F !important;
        font-size: 2rem !important;
        font-weight: 850 !important;
    }

    /* Tables */
    div[data-testid="stDataFrame"] {
        background: #FFFFFF !important;
        border: 1px solid #D8D2C8 !important;
        border-radius: 11px !important;
        overflow: hidden;
    }
    div[data-testid="stDataFrame"] * {
        color: #25213B !important;
        font-size: 0.96rem !important;
    }

    /* Info and recommendation panels */
    .info-panel {
        background: #E9F4F1 !important;
        border-left: 5px solid #087F75;
        padding: 1rem 1.15rem;
        border-radius: 9px;
        color: #174B45 !important;
        font-size: 1.02rem !important;
        margin: 0.6rem 0 1.1rem 0;
    }
    .success-panel {
        background: #FBEDE7 !important;
        border-left: 5px solid #D66A50;
        padding: 1rem 1.15rem;
        border-radius: 9px;
        color: #663426 !important;
        font-size: 1.02rem !important;
        margin: 0.6rem 0 1.1rem 0;
    }

    /* Form controls */
    input, textarea, [data-baseweb="select"] *, button {
        font-size: 1rem !important;
    }
    [data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        border-color: #B9B1A6 !important;
    }
    div[data-testid="stTextInput"] input,
    div[data-testid="stNumberInput"] input {
        color: #25213B !important;
        background: #FFFFFF !important;
    }

    hr {
        border-color: #D8D2C8 !important;
    }
</style>
""", unsafe_allow_html=True)

# Consistent chart theme
def econocausal_altair_theme():
    return {
        "config": {
            "background": "#FFFFFF",
            "axis": {
                "labelColor": "#38334A",
                "titleColor": "#30243F",
                "gridColor": "#E5E0D8",
                "domainColor": "#A69D91",
                "labelFontSize": 14,
                "titleFontSize": 15,
                "labelFont": "Arial",
                "titleFont": "Arial"
            },
            "legend": {
                "labelColor": "#38334A",
                "titleColor": "#30243F",
                "labelFontSize": 13,
                "titleFontSize": 14
            },
            "title": {
                "color": "#30243F",
                "fontSize": 18,
                "anchor": "start"
            },
            "view": {"stroke": "#EEEAE3"}
        }
    }

alt.themes.register("econocausal", econocausal_altair_theme)
alt.themes.enable("econocausal")

CHART_CONFIG = {
    "background": "#FFFFFF",
    "axis": {
        "labelColor": "#38334A",
        "titleColor": "#30243F",
        "gridColor": "#E5E0D8",
        "domainColor": "#A69D91",
        "labelFontSize": 15,
        "titleFontSize": 16
    },
    "legend": {
        "labelColor": "#38334A",
        "titleColor": "#30243F",
        "labelFontSize": 15
    },
    "title": {
        "color": "#30243F",
        "fontSize": 19,
        "anchor": "start"
    },
    "view": {"stroke": "transparent"}
}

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
INR_PER_GBP = BUDGET_INR / BUDGET_GBP

MODERATE_RESPONSE = 79065.52
HIGH_RESPONSE = 18590.97

MODERATE_ATE = 54.4255
HIGH_ATE = 54.5669

MODERATE_CI = (48.3325, 60.5185)
HIGH_CI = (16.6642, 92.4695)

MODERATE_WINSORIZED = 35.957
HIGH_WINSORIZED = 14.393

CURRENCY_NOTE = (
    "The campaign budget is ₹10,000. The optimization calculation uses "
    "its converted GBP equivalent (£78.46); estimated discount costs "
    "and remaining balances are therefore displayed in GBP."
)


def safe_sum(data, column):
    """Return a numeric column sum, or zero if the column is unavailable."""
    if column not in data.columns:
        return 0.0
    return float(pd.to_numeric(data[column], errors="coerce").fillna(0).sum())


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
        "Selected" if pair in selected_pairs
        else "Eligible - Not Selected Within Budget"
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

# ============================================================
# 5. SIDEBAR NAVIGATION
# ============================================================

with st.sidebar:
    st.markdown("## 📊 ECONOCAUSAL")
    st.caption("CAUSAL AI | PRICING ANALYTICS")
    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Executive Overview",
            "Budget & Strategy",
            "Discount Recommendations",
            "Candidate Analysis",
            "Causal Insights",
            "Business Insights"
        ],
        label_visibility="visible"
    )

    st.divider()
    st.caption("Double Machine Learning")
    st.caption("Selective Discount Optimization")
    st.markdown(
        "<small>Data Science Project</small>",
        unsafe_allow_html=True
    )

# ============================================================
# 6. COMMON HEADER
# ============================================================

st.markdown('<p class="eyebrow">Causal AI-powered pricing analytics</p>',
            unsafe_allow_html=True)
st.markdown('<p class="main-title">EconoCausal</p>',
            unsafe_allow_html=True)
st.markdown(
    '<p class="sub-title">Selective Discount Optimization using '
    'Double Machine Learning</p>',
    unsafe_allow_html=True
)

# ============================================================
# PAGE 1: EXECUTIVE OVERVIEW
# ============================================================

if page == "Executive Overview":

    st.header("Executive Overview")
    st.markdown(
        '<p class="section-intro">A high-level view of the selective '
        'discount optimization results.</p>',
        unsafe_allow_html=True
    )

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Moderate Discount Selections", f"{moderate_count:,}")
    k2.metric("High Discount Selections", f"{high_count:,}")
    k3.metric("Total Strategy Selections", f"{moderate_count + high_count:,}")
    k4.metric("Campaign Budget", f"₹{BUDGET_INR:,.0f}")

    st.caption(
        "Selections are counted separately. A customer-product pair may "
        "appear in both strategy shortlists."
    )
    st.markdown(
        f'<div class="info-panel">{CURRENCY_NOTE}</div>',
        unsafe_allow_html=True
    )

    st.divider()
    st.subheader("Candidate Selection Distribution")

    selected_strategy = st.selectbox(
        "Choose discount strategy",
        ["Moderate Discount", "High Discount"],
        key="overview_strategy"
    )

    candidate_data = (
        moderate_analysis
        if selected_strategy == "Moderate Discount"
        else high_analysis
    )

    selection_counts = (
        candidate_data["Selection Status"]
        .value_counts()
        .rename_axis("Status")
        .reset_index(name="Count")
    )

    donut = (
        alt.Chart(selection_counts)
        .mark_arc(innerRadius=78, outerRadius=132, cornerRadius=5)
        .encode(
            theta=alt.Theta("Count:Q", stack=True),
            color=alt.Color(
                "Status:N",
                scale=alt.Scale(
                    domain=[
                        "Selected",
                        "Eligible - Not Selected Within Budget"
                    ],
                    range=["#087F75", "#E5E0D8"]
                ),
                legend=alt.Legend(title="Selection status")
            ),
            tooltip=[
                alt.Tooltip("Status:N"),
                alt.Tooltip("Count:Q", format=",")
            ]
        )
        .properties(height=330)
        .configure_view(stroke=None)
    )

    left, right = st.columns([1.05, 1])
    with left:
        st.altair_chart(donut, use_container_width=True)
    with right:
        st.subheader("Campaign Summary")
        st.metric("Eligible Candidates", f"{len(candidate_data):,}")
        st.metric(
            "Selected",
            f"{(candidate_data['Selection Status'] == 'Selected').sum():,}"
        )
        st.metric(
            "Eligible - Not Selected Within Budget",
            f"{(candidate_data['Selection Status'] != 'Selected').sum():,}"
        )

    st.divider()
    st.subheader("Strategy Snapshot")

    strategy_snapshot = pd.DataFrame({
        "Strategy": ["Moderate Discount", "High Discount"],
        "Selected Pairs": [moderate_count, high_count],
        "Estimated Quantity Response": [
            MODERATE_RESPONSE, HIGH_RESPONSE
        ]
    })

    st.dataframe(
        strategy_snapshot,
        hide_index=True,
        use_container_width=True,
        height=150,
        column_config={
            "Selected Pairs": st.column_config.NumberColumn(format="%d"),
            "Estimated Quantity Response": st.column_config.NumberColumn(
                format="%,.2f"
            )
        }
    )

# ============================================================
# PAGE 2: BUDGET AND STRATEGY
# ============================================================

elif page == "Budget & Strategy":

    st.header("Budget & Strategy Analysis")
    st.markdown(
        '<p class="section-intro">Explore estimated campaign spending, '
        'budget utilization and the two alternative discount strategies.</p>',
        unsafe_allow_html=True
    )

    strategy = st.selectbox(
        "Select strategy for budget breakdown",
        ["Moderate Discount", "High Discount"],
        key="budget_strategy"
    )

    if strategy == "Moderate Discount":
        spend = moderate_spend
        remaining = moderate_remaining
        response = MODERATE_RESPONSE
        selected_count = moderate_count
    else:
        spend = high_spend
        remaining = high_remaining
        response = HIGH_RESPONSE
        selected_count = high_count

    utilization = (spend / BUDGET_GBP * 100) if BUDGET_GBP else 0

    b1, b2, b3 = st.columns(3)
    b1.metric("Estimated Budget Used", f"£{spend:,.2f}")
    b2.metric("Estimated Budget Remaining", f"£{remaining:,.2f}")
    b3.metric("Budget Utilization", f"{utilization:.2f}%")

    st.markdown(
        f'<div class="info-panel">{CURRENCY_NOTE}</div>',
        unsafe_allow_html=True
    )

    st.divider()
    st.subheader("Budget Allocation")

    budget_breakdown = pd.DataFrame({
        "Category": ["Used", "Remaining"],
        "Amount": [spend, remaining]
    })

    # A compact horizontal stacked bar communicates allocation without
    # repeating the donut chart used on the overview page.
    budget_bar = (
        alt.Chart(budget_breakdown)
        .mark_bar(size=42, cornerRadius=7)
        .encode(
            x=alt.X(
                "Amount:Q",
                stack="zero",
                title="Estimated budget (£)",
                scale=alt.Scale(domain=[0, BUDGET_GBP])
            ),
            y=alt.Y("Strategy:N", title=None),
            color=alt.Color(
                "Category:N",
                scale=alt.Scale(
                    domain=["Used", "Remaining"],
                    range=["#49345F", "#E5E0D8"]
                ),
                legend=alt.Legend(orient="bottom")
            ),
            tooltip=[
                "Category",
                alt.Tooltip("Amount:Q", format="£,.2f")
            ]
        )
        .properties(height=150)
    )

    budget_breakdown["Strategy"] = strategy
    budget_bar = (
        alt.Chart(budget_breakdown)
        .mark_bar(size=48, cornerRadius=7)
        .encode(
            x=alt.X(
                "Amount:Q",
                stack="zero",
                title="Estimated budget (£)",
                scale=alt.Scale(domain=[0, BUDGET_GBP])
            ),
            y=alt.Y("Strategy:N", title=None),
            color=alt.Color(
                "Category:N",
                scale=alt.Scale(
                    domain=["Used", "Remaining"],
                    range=["#49345F", "#E5E0D8"]
                ),
                legend=alt.Legend(orient="bottom")
            ),
            tooltip=[
                "Category",
                alt.Tooltip("Amount:Q", format="£,.2f")
            ]
        )
        .properties(height=150)
    )
    st.altair_chart(budget_bar, use_container_width=True)

    st.progress(min(max(utilization / 100, 0.0), 1.0))
    st.caption(f"{utilization:.2f}% of the converted GBP budget is estimated to be used.")

    st.divider()
    st.subheader("Estimated Quantity Response by Strategy")

    response_data = pd.DataFrame({
        "Strategy": ["Moderate Discount", "High Discount"],
        "Response": [MODERATE_RESPONSE, HIGH_RESPONSE]
    })

    response_chart = (
        alt.Chart(response_data)
        .mark_bar(cornerRadiusEnd=8, size=42)
        .encode(
            x=alt.X("Response:Q", title="Estimated quantity response"),
            y=alt.Y("Strategy:N", title=None, sort="-x"),
            color=alt.Color(
                "Strategy:N",
                scale=alt.Scale(
                    domain=["Moderate Discount", "High Discount"],
                    range=["#087F75", "#D66A50"]
                ),
                legend=None
            ),
            tooltip=[
                "Strategy",
                alt.Tooltip("Response:Q", format=",.2f")
            ]
        )
        .properties(height=190)
    )
    st.altair_chart(response_chart, use_container_width=True)

    st.caption(
        "These are model-estimated quantity response values from the "
        "budget-constrained scenarios, not actual sales or profit."
    )

    st.divider()
    st.subheader("Strategy Comparison")

    comparison = pd.DataFrame({
        "Metric": [
            "Selected customer-product pairs",
            "Estimated budget used (£)",
            "Estimated budget remaining (£)",
            "Budget utilization (%)",
            "Estimated quantity response"
        ],
        "Moderate Discount": [
            moderate_count,
            round(moderate_spend, 2),
            round(moderate_remaining, 2),
            round(moderate_spend / BUDGET_GBP * 100, 2),
            MODERATE_RESPONSE
        ],
        "High Discount": [
            high_count,
            round(high_spend, 2),
            round(high_remaining, 2),
            round(high_spend / BUDGET_GBP * 100, 2),
            HIGH_RESPONSE
        ]
    })

    st.dataframe(comparison, hide_index=True, use_container_width=True)

# ============================================================
# PAGE 3: DISCOUNT RECOMMENDATIONS
# ============================================================

elif page == "Discount Recommendations":

    st.header("Selective Discount Recommendations")
    st.markdown(
        '<p class="section-intro">Search, inspect and download customer-product '
        'pairs selected by the budget-constrained optimization model.</p>',
        unsafe_allow_html=True
    )

    strategy = st.selectbox(
        "Choose discount strategy",
        ["Moderate Discount", "High Discount"],
        key="recommendation_strategy"
    )

    if strategy == "Moderate Discount":
        data = moderate_recommendations.copy()
        strategy_name = "moderate"
    else:
        data = high_recommendations.copy()
        strategy_name = "high"

    st.metric("Selected Customer-Product Pairs", f"{len(data):,}")
    st.divider()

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

    st.write(f"Showing **{len(filtered_data):,}** matching records.")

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

    st.header("Candidate Analysis")
    st.markdown(
        '<p class="section-intro">Understand how the budget optimization '
        'process selected candidates from each eligible shortlist.</p>',
        unsafe_allow_html=True
    )

    strategy = st.selectbox(
        "Choose candidate group",
        ["Moderate Discount", "High Discount"],
        key="candidate_strategy"
    )

    if strategy == "Moderate Discount":
        data = moderate_analysis.copy()
        filename = "moderate_candidate_analysis.csv"
    else:
        data = high_analysis.copy()
        filename = "high_candidate_analysis.csv"

    selected_data = data[
        data["Selection Status"] == "Selected"
    ].copy()
    not_selected_data = data[
        data["Selection Status"] != "Selected"
    ].copy()

    c1, c2, c3 = st.columns(3)
    c1.metric("Eligible Candidates", f"{len(data):,}")
    c2.metric("Selected", f"{len(selected_data):,}")
    c3.metric("Eligible - Not Selected Within Budget", f"{len(not_selected_data):,}")

    st.caption(
        "'Not selected within budget' means the pair was in the eligible "
        "shortlist but was not allocated in this optimization run. It does "
        "not mean the customer should never receive a discount."
    )

    st.divider()
    st.subheader("Selection Distribution")

    distribution = pd.DataFrame({
        "Status": ["Selected", "Eligible - Not Selected Within Budget"],
        "Count": [len(selected_data), len(not_selected_data)]
    })

    # Lollipop-style chart gives a different visual treatment from the
    # overview donut chart.
    base = alt.Chart(distribution).encode(
        y=alt.Y("Status:N", title=None, sort="-x")
    )
    bars = base.mark_bar(
        cornerRadiusEnd=7,
        size=24,
        color="#E5E0D8"
    ).encode(
        x=alt.X("Count:Q", title="Number of candidate pairs"),
        tooltip=["Status", alt.Tooltip("Count:Q", format=",")]
    )
    points = base.mark_point(
        filled=True,
        size=150,
        color="#087F75"
    ).encode(
        x="Count:Q",
        tooltip=["Status", alt.Tooltip("Count:Q", format=",")]
    )
    st.altair_chart(
        (bars + points).properties(height=180),
        use_container_width=True
    )

    st.divider()
    st.subheader("Explore Candidate Records")

    status_filter = st.selectbox(
        "Filter by selection status",
        [
            "All Candidates",
            "Selected",
            "Eligible - Not Selected Within Budget"
        ],
        key="candidate_status_filter"
    )

    search1, search2 = st.columns(2)
    with search1:
        candidate_customer_search = st.text_input(
            "Search Customer ID", key="candidate_customer_search"
        )
    with search2:
        candidate_product_search = st.text_input(
            "Search StockCode", key="candidate_product_search"
        )

    if status_filter == "Selected":
        filtered = selected_data.copy()
    elif status_filter == "Eligible - Not Selected Within Budget":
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

    st.write(f"Displaying **{len(filtered):,}** candidate records.")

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

    st.header("Causal Impact Analysis")
    st.markdown(
        '<p class="section-intro">Explore estimated treatment effects for '
        'moderate and high discounts, including confidence intervals and '
        'outlier sensitivity.</p>',
        unsafe_allow_html=True
    )

    c1, c2 = st.columns(2)
    with c1:
        st.metric("Moderate Discount ATE", f"{MODERATE_ATE:.2f}")
        st.caption(
            f"95% confidence interval: "
            f"[{MODERATE_CI[0]:.2f}, {MODERATE_CI[1]:.2f}]"
        )
    with c2:
        st.metric("High Discount ATE", f"{HIGH_ATE:.2f}")
        st.caption(
            f"95% confidence interval: "
            f"[{HIGH_CI[0]:.2f}, {HIGH_CI[1]:.2f}]"
        )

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
        """)
        st.caption(
            "The outcome in this project is quantity change. These values "
            "should not be interpreted as revenue or profit."
        )

    st.divider()
    st.subheader("ATE with 95% Confidence Intervals")

    ci_data = pd.DataFrame({
        "Strategy": ["Moderate Discount", "High Discount"],
        "ATE": [MODERATE_ATE, HIGH_ATE],
        "Lower": [MODERATE_CI[0], HIGH_CI[0]],
        "Upper": [MODERATE_CI[1], HIGH_CI[1]]
    })

    interval_chart = (
        alt.Chart(ci_data)
        .mark_rule(strokeWidth=7, strokeCap="round")
        .encode(
            x=alt.X(
                "Lower:Q",
                title="Estimated average treatment effect",
                scale=alt.Scale(zero=False)
            ),
            x2="Upper:Q",
            y=alt.Y("Strategy:N", title=None),
            color=alt.Color(
                "Strategy:N",
                scale=alt.Scale(
                    domain=["Moderate Discount", "High Discount"],
                    range=["#087F75", "#D66A50"]
                ),
                legend=None
            ),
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
        .mark_point(filled=True, size=180, color="#172B4D")
        .encode(
            x="ATE:Q",
            y="Strategy:N",
            tooltip=["Strategy", "ATE"]
        )
    )
    st.altair_chart(
        (interval_chart + point_chart).properties(height=190),
        use_container_width=True
    )
    st.caption(
        "The horizontal line represents the 95% confidence interval; "
        "the point represents the ATE estimate."
    )

    st.divider()
    st.subheader("Original vs. Winsorized ATE")

    causal_data = pd.DataFrame({
        "Strategy": ["Moderate Discount", "High Discount"],
        "Original ATE": [MODERATE_ATE, HIGH_ATE],
        "Winsorized ATE": [
            MODERATE_WINSORIZED, HIGH_WINSORIZED
        ]
    })

    causal_long = causal_data.melt(
        id_vars="Strategy",
        var_name="Estimate Type",
        value_name="ATE"
    )

    robustness_chart = (
        alt.Chart(causal_long)
        .mark_line(point=alt.OverlayMarkDef(size=110), strokeWidth=3)
        .encode(
            x=alt.X("Strategy:N", title="Discount strategy"),
            y=alt.Y("ATE:Q", title="Estimated treatment effect"),
            color=alt.Color(
                "Estimate Type:N",
                scale=alt.Scale(
                    domain=["Original ATE", "Winsorized ATE"],
                    range=["#49345F", "#D66A50"]
                ),
                legend=alt.Legend(orient="bottom")
            ),
            tooltip=["Strategy", "Estimate Type", alt.Tooltip("ATE:Q", format=".3f")]
        )
        .properties(height=260)
    )
    st.altair_chart(robustness_chart, use_container_width=True)

    st.dataframe(
        causal_data,
        hide_index=True,
        use_container_width=True,
        column_config={
            "Original ATE": st.column_config.NumberColumn(format="%.3f"),
            "Winsorized ATE": st.column_config.NumberColumn(format="%.3f")
        }
    )

    st.markdown(
        '<div class="info-panel"><strong>Interpretation:</strong> '
        'Both strategies have positive estimated quantity effects in the '
        'reported analysis. The high-discount estimate falls more after '
        'winsorization, indicating greater sensitivity to extreme observations. '
        'These are observational, model-based estimates—not guaranteed '
        'individual outcomes or realized profit.</div>',
        unsafe_allow_html=True
    )

# ============================================================
# PAGE 6: BUSINESS INSIGHTS
# ============================================================

elif page == "Business Insights":

    st.header("Business Insights & Recommendations")
    st.markdown(
        '<p class="section-intro">Business interpretation of the selective '
        'discount optimization results.</p>',
        unsafe_allow_html=True
    )

    st.subheader("Strategy Findings")
    c1, c2 = st.columns(2)

    with c1:
        st.markdown("### Moderate Discount")
        st.metric("Selected Pairs", f"{moderate_count:,}")
        st.metric("Estimated Quantity Response", f"{MODERATE_RESPONSE:,.2f}")
        st.metric("Winsorized ATE", f"{MODERATE_WINSORIZED:.2f}")
        st.markdown("""
        - More customer-product pairs fit within the budget.
        - The winsorized estimate remains positive.
        - The estimate is less sensitive to extreme observations
          than the high-discount estimate.
        """)

    with c2:
        st.markdown("### High Discount")
        st.metric("Selected Pairs", f"{high_count:,}")
        st.metric("Estimated Quantity Response", f"{HIGH_RESPONSE:,.2f}")
        st.metric("Winsorized ATE", f"{HIGH_WINSORIZED:.2f}")
        st.markdown("""
        - Fewer customer-product pairs fit within the same budget.
        - The winsorized estimate remains positive.
        - The estimate is more sensitive to extreme observations.
        """)

    st.divider()
    st.subheader("Business Recommendation")

    st.markdown(
        '<div class="success-panel"><strong>Moderate-discount strategy:</strong> '
        'a promising option for further testing because it selected more '
        'customer-product pairs and showed greater stability in the '
        'winsorized analysis.<br><br>'
        'A controlled pilot campaign is recommended before full-scale '
        'implementation.</div>',
        unsafe_allow_html=True
    )

    st.subheader("Strategy Comparison")

    business_comparison = pd.DataFrame({
        "Business Metric": [
            "Selected customer-product pairs",
            "Estimated budget used (£)",
            "Estimated quantity response",
            "Original ATE",
            "Winsorized ATE"
        ],
        "Moderate Discount": [
            moderate_count,
            round(moderate_spend, 2),
            MODERATE_RESPONSE,
            MODERATE_ATE,
            MODERATE_WINSORIZED
        ],
        "High Discount": [
            high_count,
            round(high_spend, 2),
            HIGH_RESPONSE,
            HIGH_ATE,
            HIGH_WINSORIZED
        ]
    })

    st.dataframe(
        business_comparison,
        hide_index=True,
        use_container_width=True
    )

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
st.caption(
    "EconoCausal | Dynamic Pricing via Double Machine Learning"
)
st.caption(
    "Selective Discount Optimization | Analytics Dashboard"
)
