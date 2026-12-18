
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------
st.set_page_config(
    page_title="Income Analytics Pro",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------------
# CUSTOM CSS
# ----------------------------------
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #0b1020, #111a32);
    color: #ffffff;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111a32, #171d3b);
    border-right: 1px solid rgba(255,255,255,0.08);
}

[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #ffffff;
    letter-spacing: -1px;
}

.subtitle {
    color: #9ba9c9;
    font-size: 15px;
    margin-bottom: 25px;
}

.section-title {
    font-size: 22px;
    font-weight: 700;
    color: #ffffff;
    margin-top: 25px;
    margin-bottom: 15px;
}

.metric-card {
    background: linear-gradient(145deg, #1c2948, #17213b);
    border: 1px solid rgba(255,255,255,0.09);
    border-radius: 18px;
    padding: 22px;
    box-shadow: 0 8px 25px rgba(0,0,0,0.2);
    transition: all 0.3s ease;
}

.metric-card:hover {
    transform: translateY(-6px);
    border-color: #8b7cff;
    box-shadow: 0 12px 30px rgba(124,92,255,0.2);
}

.metric-label {
    color: #9ba9c9;
    font-size: 13px;
    font-weight: 600;
}

.metric-value {
    color: #ffffff;
    font-size: 27px;
    font-weight: 800;
    margin-top: 10px;
}

.metric-icon {
    font-size: 25px;
    margin-bottom: 10px;
}

.info-box {
    background: rgba(124, 92, 255, 0.10);
    border: 1px solid rgba(124,92,255,0.25);
    padding: 18px;
    border-radius: 14px;
    color: #d5d9ff;
}

div[data-testid="stDataFrame"] {
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 12px;
}

.stButton button {
    background: linear-gradient(90deg, #7657ff, #a16bff);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 600;
    transition: 0.3s;
}

.stButton button:hover {
    transform: scale(1.03);
    box-shadow: 0 5px 20px rgba(124,92,255,0.4);
}

#MainMenu, footer {
    visibility: hidden;
}

header[data-testid="stHeader"] {
    background: transparent;
}

</style>
""", unsafe_allow_html=True)


# ----------------------------------
# SIDEBAR
# ----------------------------------
st.sidebar.markdown("## 📊 INCOME PRO")
st.sidebar.caption("FINANCIAL ANALYTICS PLATFORM")

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "🏠 Dashboard",
        "📈 Analytics",
        "📋 Data Explorer",
        "ℹ️ About Project"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### ⚙️ Dashboard Settings")
st.sidebar.info(
    "Analyze income patterns, explore statistics "
    "and understand financial trends."
)


# ----------------------------------
# LOAD DATASET
# ----------------------------------
@st.cache_data
def load_data():
    return pd.read_csv("income.csv")

try:
    df = load_data()
except FileNotFoundError:
    st.error("⚠️ income.csv was not found. Add it to your project folder.")
    st.stop()

if "Monthly Income ($)" not in df.columns:
    st.error("Dataset must contain Monthly Income ($).")
    st.stop()

df["Monthly Income ($)"] = pd.to_numeric(
    df["Monthly Income ($)"], errors="coerce"
)

valid_df = df.dropna(subset=["Monthly Income ($)"]).copy()
income = valid_df["Monthly Income ($)"]

if income.empty:
    st.error("No valid income values found.")
    st.stop()


# ----------------------------------
# COMMON CHART THEME
# ----------------------------------
chart_template = "plotly_dark"

def style_chart(fig, height=400):
    fig.update_layout(
        template=chart_template,
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Inter",
            color="#dce3f5"
        ),
        margin=dict(l=20, r=20, t=50, b=20),
        hoverlabel=dict(
            bgcolor="#202c49",
            font_size=13
        ),
        legend=dict(
            bgcolor="rgba(0,0,0,0)"
        )
    )
    return fig


# ----------------------------------
# DASHBOARD PAGE
# ----------------------------------
if page == "🏠 Dashboard":

    st.markdown(
        '<div class="main-title">Income Analytics Dashboard</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Your financial data, transformed into meaningful insights.</div>',
        unsafe_allow_html=True
    )

    # KPI CALCULATIONS
    total = len(df)
    average = income.mean()
    highest = income.max()
    lowest = income.min()

    # KPI CARDS
    cols = st.columns(4)

    metrics = [
        ("📁", "TOTAL RECORDS", f"{total:,}"),
        ("💰", "AVERAGE INCOME", f"${average:,.2f}"),
        ("🚀", "HIGHEST INCOME", f"${highest:,.2f}"),
        ("📉", "LOWEST INCOME", f"${lowest:,.2f}")
    ]

    for col, (icon, label, value) in zip(cols, metrics):
        col.markdown(f"""
        <div class="metric-card">
            <div class="metric-icon">{icon}</div>
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">📈 Income Overview</div>',
        unsafe_allow_html=True
    )

    left, right = st.columns([1.6, 1])

    with left:
        fig = px.bar(
            valid_df.reset_index(),
            x="index",
            y="Monthly Income ($)",
            title="Income by Record",
            color="Monthly Income ($)",
            color_continuous_scale=["#536dfe", "#a16bff", "#00d4ff"],
            labels={"index": "Record Number"}
        )

        fig.update_traces(
            marker_line_width=0,
            hovertemplate="Record: %{x}<br>Income: $%{y:,.2f}<extra></extra>"
        )

        fig = style_chart(fig)
        st.plotly_chart(fig, use_container_width=True)

    with right:
        fig2 = px.histogram(
            valid_df,
            x="Monthly Income ($)",
            nbins=12,
            title="Income Distribution",
            color_discrete_sequence=["#9875ff"]
        )

        fig2.update_traces(
            marker_line_color="#ffffff",
            marker_line_width=0.5
        )

        fig2 = style_chart(fig2)
        st.plotly_chart(fig2, use_container_width=True)

    # STATISTICS
    st.markdown(
        '<div class="section-title">📊 Statistical Insights</div>',
        unsafe_allow_html=True
    )

    stat1, stat2, stat3 = st.columns(3)

    stat1.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">MEDIAN INCOME</div>
        <div class="metric-value">${income.median():,.2f}</div>
    </div>
    """, unsafe_allow_html=True)

    stat2.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">STANDARD DEVIATION</div>
        <div class="metric-value">${income.std():,.2f}</div>
    </div>
    """, unsafe_allow_html=True)

    stat3.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">TOTAL INCOME</div>
        <div class="metric-value">${income.sum():,.2f}</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown(
        "<div class='info-box'>✨ Dashboard successfully loaded. "
        "Explore your income data using the navigation menu.</div>",
        unsafe_allow_html=True
    )


# ----------------------------------
# ANALYTICS PAGE
# ----------------------------------
elif page == "📈 Analytics":

    st.markdown(
        '<div class="main-title">Advanced Analytics</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Explore statistical patterns and income distribution.</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        fig = px.box(
            valid_df,
            y="Monthly Income ($)",
            title="Income Spread and Outliers",
            color_discrete_sequence=["#9b7bff"]
        )
        fig = style_chart(fig)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.violin(
            valid_df,
            y="Monthly Income ($)",
            box=True,
            points="all",
            title="Income Density",
            color_discrete_sequence=["#00c9db"]
        )
        fig = style_chart(fig)
        st.plotly_chart(fig, use_container_width=True)

    st.markdown(
        '<div class="section-title">📊 Descriptive Statistics</div>',
        unsafe_allow_html=True
    )

    stats = income.describe().to_frame("Monthly Income")
    st.dataframe(stats, use_container_width=True)


# ----------------------------------
# DATA EXPLORER PAGE
# ----------------------------------
elif page == "📋 Data Explorer":

    st.markdown(
        '<div class="main-title">Income Data Explorer</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Filter, search and download your dataset.</div>',
        unsafe_allow_html=True
    )

    minimum = float(income.min())
    maximum = float(income.max())

    if minimum < maximum:
        selected_range = st.slider(
            "Filter income range ($)",
            min_value=minimum,
            max_value=maximum,
            value=(minimum, maximum)
        )

        filtered_df = valid_df[
            valid_df["Monthly Income ($)"].between(
                selected_range[0], selected_range[1]
            )
        ]
    else:
        filtered_df = valid_df.copy()

    search = st.text_input("🔍 Search dataset")

    if search:
        mask = filtered_df.astype(str).apply(
            lambda col: col.str.contains(
                search, case=False, na=False
            )
        ).any(axis=1)

        filtered_df = filtered_df[mask]

    st.write(f"Showing **{len(filtered_df)}** records")

    st.dataframe(
        filtered_df.sort_values(
            "Monthly Income ($)", ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )

    csv = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇️ Download Filtered Data",
        data=csv,
        file_name="income_analysis.csv",
        mime="text/csv"
    )


# ----------------------------------
# ABOUT PAGE
# ----------------------------------
elif page == "ℹ️ About Project":

    st.markdown(
        '<div class="main-title">About This Project</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">A modern financial data analytics application.</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="metric-card">
        <h2>📊 Income Analytics Pro</h2>
        <p>Built using Python, Streamlit, Pandas and Plotly.</p>
        <hr>
        <h4>Project Features</h4>
        <ul>
            <li>Income data visualization</li>
            <li>Statistical analysis</li>
            <li>Interactive charts</li>
            <li>Income distribution analysis</li>
            <li>Dataset filtering and searching</li>
            <li>CSV data export</li>
        </ul>
        <br>
        <p>Designed to convert raw financial data into useful insights.</p>
    </div>
    """, unsafe_allow_html=True)

    st.success("Income Analytics Pro is ready!")
