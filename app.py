import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from pathlib import Path

# ---------------------------------------------------------
# EconoCausal Dashboard
# Dynamic Pricing via Double Machine Learning
# ---------------------------------------------------------

st.set_page_config(
    page_title="EconoCausal | Causal Pricing Dashboard",
    page_icon="📊",
    layout="wide",
)

# ---------- Styling ----------
st.markdown("""
<style>
    .main-title {
        font-size: 2.2rem;
        font-weight: 700;
        color: #142248;
        margin-bottom: 0;
    }
    .subtitle {
        color: #5a606c;
        font-size: 1rem;
        margin-top: 0;
    }
    .section-title {
        color: #142248;
        font-size: 1.35rem;
        font-weight: 650;
        margin-top: 1rem;
    }
    .note {
        background: #f3f7e5;
        padding: 0.9rem 1rem;
        border-radius: 10px;
        border-left: 5px solid #8ba900;
    }
    .warning {
        background: #fff7e6;
        padding: 0.9rem 1rem;
        border-radius: 10px;
        border-left: 5px solid #e6a52e;
    }
</style>
""", unsafe_allow_html=True)

# ---------- Paths ----------
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

CAUSAL_FILE = DATA_DIR / "causal_data.csv"
ALLOCATION_FILE = DATA_DIR / "final_allocation_matrix.csv"
SUMMARY_FILE = DATA_DIR / "optimization_summary.csv"
GRAPH_FILE = BASE_DIR / "notebooks" / "causal_model.png"

# ---------- Known project results ----------
# These are the results already obtained in the project analysis.
ORIGINAL_ROWS = 1_067_371
CLEANED_ROWS = 802_632
CUSTOMER_PRODUCT_PAIRS = 480_971
PREVIOUS_TRANSACTION_ROWS = 321_661
CAUSAL_ROWS = 22_652

PRICE_INCREASES = 13_616
PRICE_DECREASES = 9_036

ATE = -32.9967
CI_LOW = -39.4458
CI_HIGH = -26.5475

POSITIVE_ITE = 1_489

DOWHY_EFFECT = -51.9328

# ---------- Load data ----------
@st.cache_data
def load_data():
    causal = pd.read_csv(CAUSAL_FILE) if CAUSAL_FILE.exists() else pd.DataFrame()
    allocation = pd.read_csv(ALLOCATION_FILE) if ALLOCATION_FILE.exists() else pd.DataFrame()
    summary = pd.read_csv(SUMMARY_FILE) if SUMMARY_FILE.exists() else pd.DataFrame()
    return causal, allocation, summary

causal, allocation, summary = load_data()

# ---------- Header ----------
st.markdown('<div class="main-title">EconoCausal</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Dynamic Pricing via Double Machine Learning</div>',
    unsafe_allow_html=True
)

st.markdown(
    "**Transaction History → Causal Price Effects → Pricing Decisions**"
)

st.sidebar.title("EconoCausal")
page = st.sidebar.radio(
    "Navigate",
    [
        "Overview",
        "Causal Analysis",
        "Causal Validation",
        "Pricing Recommendation",
    ],
)

st.sidebar.markdown("---")
st.sidebar.caption("Academic decision-support prototype")
st.sidebar.caption("DML + DoWhy + Prescriptive Optimization")

# =========================================================
# PAGE 1 — OVERVIEW
# =========================================================
if page == "Overview":

    st.markdown('<div class="section-title">Project Overview</div>', unsafe_allow_html=True)

    st.write(
        "EconoCausal estimates how an observed price change is associated with "
        "change in customer purchase quantity, while accounting for selected "
        "historical covariates. The estimated effects are then used as inputs "
        "to a prescriptive pricing optimization prototype."
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Original Transactions", f"{ORIGINAL_ROWS:,}")
    c2.metric("Cleaned Sales", f"{CLEANED_ROWS:,}")
    c3.metric("Causal Observations", f"{CAUSAL_ROWS:,}")
    c4.metric("DML ATE", f"{ATE:.2f} units")

    st.markdown("### Data-to-Causal Pipeline")

    pipeline = pd.DataFrame({
        "Stage": [
            "Original UCI transactions",
            "Valid sales rows",
            "Customer-product pairs",
            "Rows with previous transaction",
            "Final causal observations",
        ],
        "Observations": [
            ORIGINAL_ROWS,
            CLEANED_ROWS,
            CUSTOMER_PRODUCT_PAIRS,
            PREVIOUS_TRANSACTION_ROWS,
            CAUSAL_ROWS,
        ],
    })

    fig = px.bar(
        pipeline,
        x="Stage",
        y="Observations",
        text="Observations",
        title="Construction of the Causal Dataset",
    )
    fig.update_traces(texttemplate="%{text:,}", textposition="outside")
    fig.update_layout(
        xaxis_title="",
        yaxis_title="Number of observations",
        height=430,
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown(
        '<div class="note"><b>Key idea:</b> Causal inference requires a before-and-after '
        'comparison. Therefore, the final causal sample contains observations with '
        'the required previous transaction information and an observed price change.</div>',
        unsafe_allow_html=True,
    )

# =========================================================
# PAGE 2 — CAUSAL ANALYSIS
# =========================================================
elif page == "Causal Analysis":

    st.markdown('<div class="section-title">Causal Analysis</div>', unsafe_allow_html=True)

    st.write(
        "The treatment is binary: T = 1 for an observed price increase and "
        "T = 0 for an observed price decrease. The outcome is the change in "
        "quantity between the current and previous transaction."
    )

    c1, c2, c3 = st.columns(3)
    c1.metric("Price Increase", f"{PRICE_INCREASES:,}")
    c2.metric("Price Decrease", f"{PRICE_DECREASES:,}")
    c3.metric("Positive Estimated Effects", f"{POSITIVE_ITE:,}")

    # Treatment distribution
    treatment_df = pd.DataFrame({
        "Treatment": ["Price Increase", "Price Decrease"],
        "Observations": [PRICE_INCREASES, PRICE_DECREASES],
    })

    fig = px.bar(
        treatment_df,
        x="Treatment",
        y="Observations",
        text="Observations",
        title="Treatment Distribution",
    )
    fig.update_traces(texttemplate="%{text:,}", textposition="outside")
    fig.update_layout(height=380)
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Estimated Average Treatment Effect")

    c1, c2 = st.columns(2)

    with c1:
        st.metric("ATE", f"{ATE:.2f} units")
        st.write(f"95% Confidence Interval: **[{CI_LOW:.2f}, {CI_HIGH:.2f}]**")

    with c2:
        st.markdown(
            '<div class="note"><b>Interpretation:</b> The DML estimate is approximately '
            '−33 units. Under the observed-data causal assumptions, the price-increase '
            'treatment is associated with about 33 fewer units of quantity change '
            'compared with the price-decrease treatment, conditional on the observed '
            'covariates.</div>',
            unsafe_allow_html=True,
        )

    # Effect distribution if ITE column is available
    effect_candidates = [
        "ITE", "ite", "treatment_effect",
        "Individual_Treatment_Effect",
        "individual_treatment_effect",
        "effect"
    ]

    effect_col = next((c for c in effect_candidates if c in causal.columns), None)

    if effect_col is not None:
        st.markdown("### Estimated Treatment-Effect Distribution")

        effect_values = pd.to_numeric(causal[effect_col], errors="coerce").dropna()

        fig = px.histogram(
            x=effect_values,
            nbins=50,
            title="Distribution of Estimated Treatment Effects",
        )
        fig.update_layout(
            xaxis_title="Estimated treatment effect",
            yaxis_title="Number of observations",
            height=420,
        )
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Model Performance / Causal Estimate")

    p1, p2, p3 = st.columns(3)
    p1.metric("DML ATE", f"{ATE:.2f} units")
    p2.metric("95% CI Lower", f"{CI_LOW:.2f}")
    p3.metric("95% CI Upper", f"{CI_HIGH:.2f}")

    st.markdown(
        '<div class="note"><b>How to report performance:</b> Because DML estimates '
        'causal treatment effects rather than class labels, a single percentage '
        'such as classification accuracy is not the appropriate primary metric. '
        'The project reports the estimated treatment effect, its confidence interval, '
        'and causal robustness checks.</div>',
        unsafe_allow_html=True,
    )

    st.caption(
        "Note: DML treatment effects are model-based causal-effect estimates. "
        "They should not be interpreted as directly observed individual causal effects."
    )

# =========================================================
# PAGE 3 — CAUSAL VALIDATION
# =========================================================
elif page == "Causal Validation":

    st.markdown('<div class="section-title">Causal Validation</div>', unsafe_allow_html=True)

    st.write(
        "DoWhy is used to represent the causal assumptions with a graph and "
        "to perform refutation tests. These tests provide robustness evidence "
        "under the specified assumptions; they do not prove causality."
    )

    if GRAPH_FILE.exists():
        st.image(
            str(GRAPH_FILE),
            caption="Causal graph used for the DoWhy analysis",
            use_container_width=True,
        )
    else:
        st.info(
            "causal_model.png was not found. Keep the image inside the "
            "notebooks folder to display the causal graph."
        )

    st.markdown("### Refutation Tests")

    validation_df = pd.DataFrame({
        "Refutation Test": [
            "Random Common Cause",
            "Placebo Treatment",
            "Data Subset (80%)",
        ],
        "Original Effect": [
            DOWHY_EFFECT,
            DOWHY_EFFECT,
            DOWHY_EFFECT,
        ],
        "New Effect": [
            DOWHY_EFFECT,
            -0.18,
            -51.97,
        ],
        "p-value": [
            0.98,
            0.98,
            1.00,
        ],
        "Interpretation": [
            "Effect remained essentially unchanged",
            "Placebo effect moved close to zero",
            "Effect remained very similar",
        ],
    })

    st.dataframe(validation_df, use_container_width=True, hide_index=True)

    st.markdown(
        '<div class="note"><b>Validation takeaway:</b> The refutation checks produced '
        'stable results for the tested perturbations, supporting the robustness of '
        'the causal estimate under the specified causal model and assumptions.</div>',
        unsafe_allow_html=True,
    )

# =========================================================
# PAGE 4 — PRICING RECOMMENDATION
# =========================================================
elif page == "Pricing Recommendation":

    st.markdown('<div class="section-title">Prescriptive Pricing Recommendation</div>',
                unsafe_allow_html=True)

    st.write(
        "The optimization layer uses estimated treatment effects to demonstrate "
        "how a fixed pricing/discount budget can be allocated across selected "
        "customer-product observations."
    )

    # Read optimization summary when available
    summary_dict = {}
    if not summary.empty and {"Metric", "Value"}.issubset(summary.columns):
        summary_dict = dict(zip(summary["Metric"], summary["Value"]))

    budget = float(summary_dict.get("Marketing budget", 1000))
    benefit = float(summary_dict.get("Expected benefit", 372025.73))
    cost = float(summary_dict.get("Discount cost", 1000))
    net_value = float(summary_dict.get("Net value", benefit - cost))
    remaining = float(summary_dict.get("Budget remaining", budget - cost))
    optimized = int(float(summary_dict.get("Observations optimized",
                                           summary_dict.get("Customers optimized", 100))))

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Marketing Budget", f"₹{budget:,.0f}")
    c2.metric("Expected Benefit", f"₹{benefit:,.2f}")
    c3.metric("Net Value", f"₹{net_value:,.2f}")
    c4.metric("Budget Remaining", f"₹{remaining:,.2f}")

    st.markdown("### Recommended Allocation")

    if not allocation.empty:

        # Try to identify discount and allocation columns
        discount_candidates = [
            "Discount", "discount", "Discount_Level",
            "Discount Level", "discount_level"
        ]
        count_candidates = [
            "Count", "count", "Observations",
            "Allocated", "Allocation", "Number"
        ]

        discount_col = next((c for c in discount_candidates if c in allocation.columns), None)
        count_col = next((c for c in count_candidates if c in allocation.columns), None)

        if discount_col and count_col:
            display_alloc = allocation[[discount_col, count_col]].copy()
            display_alloc.columns = ["Discount", "Observations"]

            fig = px.bar(
                display_alloc,
                x="Discount",
                y="Observations",
                text="Observations",
                title="Optimized Discount Allocation",
            )
            fig.update_traces(textposition="outside")
            fig.update_layout(height=420)
            st.plotly_chart(fig, use_container_width=True)

            st.markdown("#### Allocation Summary")
            st.dataframe(
                display_alloc,
                use_container_width=True,
                hide_index=True
            )

            # Show the highest-priority observations when the detailed columns exist.
            priority_cols = [
                c for c in [
                    "Customer ID", "StockCode", "ITE",
                    "Recommended_Discount", "Expected_Benefit", "Net_Value"
                ] if c in allocation.columns
            ]

            if priority_cols:
                st.markdown("#### Top Recommended Observations")
                top_alloc = allocation.copy()

                sort_col = next(
                    (c for c in ["ITE", "Expected_Benefit", "Net_Value"]
                     if c in top_alloc.columns),
                    None
                )
                if sort_col:
                    top_alloc[sort_col] = pd.to_numeric(
                        top_alloc[sort_col], errors="coerce"
                    )
                    top_alloc = top_alloc.sort_values(
                        sort_col, ascending=False
                    ).head(10)

                st.dataframe(
                    top_alloc[priority_cols],
                    use_container_width=True,
                    hide_index=True
                )
        else:
            st.dataframe(allocation, use_container_width=True, hide_index=True)

    else:
        # Fallback to the allocation already obtained in the project
        fallback = pd.DataFrame({
            "Discount": ["0%", "5%", "10%", "15%", "20%"],
            "Observations": [78, 1, 1, 1, 19],
        })

        fig = px.bar(
            fallback,
            x="Discount",
            y="Observations",
            text="Observations",
            title="Optimized Discount Allocation",
        )
        fig.update_traces(textposition="outside")
        fig.update_layout(height=420)
        st.plotly_chart(fig, use_container_width=True)

        st.dataframe(fallback, use_container_width=True, hide_index=True)

    st.markdown(
        '<div class="warning"><b>Important methodological note:</b> The available '
        'dataset contains an observed binary price-change treatment, not randomized '
        '0%/5%/10%/15%/20% discount treatments. Therefore, this optimization is a '
        '<b>prescriptive prototype</b> that uses an assumed linear scaling of treatment '
        'effects across discount levels, not a validated personalized discount-response model.</div>',
        unsafe_allow_html=True,
    )

    st.markdown("### Final Business Interpretation")

    st.write(
        f"The current optimization prototype allocates a fixed ₹{budget:,.0f} "
        f"budget across {optimized} selected observations. The optimization "
        "is intended to demonstrate how causal-effect estimates can feed into "
        "a constrained pricing decision."
    )

# =========================================================
# FINAL CONCLUSION
# =========================================================
if page == "Pricing Recommendation":
    st.markdown("### Project Conclusion")
    st.markdown(
        '<div class="note"><b>EconoCausal moves from transaction history to causal '
        'price-effect estimation and finally to prescriptive pricing decisions.</b><br><br>'
        'The dashboard brings together data preparation, DML estimation, causal '
        'validation and constrained optimization in one decision-support workflow.</div>',
        unsafe_allow_html=True,
    )

# ---------- Footer ----------
st.markdown("---")
st.caption(
    "EconoCausal • Dynamic Pricing via Double Machine Learning • "
    "Academic project / decision-support prototype"
)
