
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Income Analysis Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Income Analysis Dashboard")
st.write("Data Analysis using Python and Streamlit")

st.sidebar.title("Project Information")
st.sidebar.info(
    "This application explores monthly income data "
    "using statistical summaries and visualizations."
)

try:
    df = pd.read_csv("income.csv")
except FileNotFoundError:
    st.error("income.csv was not found in the repository.")
    st.stop()

st.subheader("Dataset Preview")
st.dataframe(df, use_container_width=True)

if "Monthly Income ($)" not in df.columns:
    st.error("The dataset must contain 'Monthly Income ($)'.")
    st.stop()

income = pd.to_numeric(
    df["Monthly Income ($)"], errors="coerce"
).dropna()

if income.empty:
    st.error("No valid income values were found.")
    st.stop()

st.subheader("Income Summary")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Records", len(df))
col2.metric("Average Income", f"${income.mean():,.2f}")
col3.metric("Highest Income", f"${income.max():,.2f}")
col4.metric("Lowest Income", f"${income.min():,.2f}")

st.subheader("Statistical Description")
st.dataframe(income.describe().to_frame("Monthly Income"))

st.subheader("Monthly Income Chart")

fig, ax = plt.subplots()
ax.bar(range(len(income)), income)
ax.set_xlabel("Record Number")
ax.set_ylabel("Monthly Income ($)")
ax.set_title("Monthly Income by Record")
st.pyplot(fig)

st.subheader("Income Distribution")

fig2, ax2 = plt.subplots()
ax2.hist(income, bins=10, edgecolor="black")
ax2.set_xlabel("Monthly Income ($)")
ax2.set_ylabel("Frequency")
ax2.set_title("Distribution of Monthly Income")
st.pyplot(fig2)

st.subheader("Income Data Table")
st.dataframe(
    df.sort_values("Monthly Income ($)", ascending=False),
    use_container_width=True
)

st.success("Income analysis completed successfully!")
