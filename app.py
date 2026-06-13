import streamlit as st
import pandas as pd

# --------------------------------
# PAGE CONFIG
# --------------------------------

st.set_page_config(
    page_title="LinkedIn Job Market Dashboard",
    layout="wide"
)

# --------------------------------
# LOAD DATA
# --------------------------------

@st.cache_data
def load_data():
    return pd.read_csv("postings.csv")

df = load_data()

# --------------------------------
# SIDEBAR
# --------------------------------

st.sidebar.title("Filters")

locations = sorted(df["location"].dropna().unique())

selected_location = st.sidebar.selectbox(
    "Select Location",
    ["All"] + locations
)

if selected_location != "All":
    df = df[df["location"] == selected_location]

# --------------------------------
# TITLE
# --------------------------------

st.title("📊 LinkedIn Job Market Dashboard")

st.markdown("---")

# --------------------------------
# KPI CARDS
# --------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Jobs",
        len(df)
    )

with col2:
    st.metric(
        "Total Companies",
        df["company_name"].nunique()
    )

with col3:
    st.metric(
        "Total Locations",
        df["location"].nunique()
    )

st.markdown("---")

# --------------------------------
# TOP JOB TITLES
# --------------------------------

st.subheader("🔥 Top 10 Job Titles")

top_jobs = (
    df["title"]
    .value_counts()
    .head(10)
)

st.bar_chart(top_jobs)

# --------------------------------
# TOP LOCATIONS
# --------------------------------

st.subheader("📍 Top 10 Hiring Locations")

top_locations = (
    df["location"]
    .value_counts()
    .head(10)
)

st.bar_chart(top_locations)

# --------------------------------
# TOP COMPANIES
# --------------------------------

st.subheader("🏢 Top Hiring Companies")

top_companies = (
    df["company_name"]
    .value_counts()
    .head(10)
)

st.bar_chart(top_companies)

# --------------------------------
# WORK TYPE DISTRIBUTION
# --------------------------------

st.subheader("💼 Work Type Distribution")

work_type = (
    df["formatted_work_type"]
    .value_counts()
)

st.bar_chart(work_type)

# --------------------------------
# SALARY ANALYSIS
# --------------------------------

st.subheader("💰 Salary Statistics")

salary_df = df[
    df["normalized_salary"].notna()
]

if len(salary_df) > 0:

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Average Salary",
            f"${salary_df['normalized_salary'].mean():,.0f}"
        )

    with col2:
        st.metric(
            "Maximum Salary",
            f"${salary_df['normalized_salary'].max():,.0f}"
        )

    with col3:
        st.metric(
            "Minimum Salary",
            f"${salary_df['normalized_salary'].min():,.0f}"
        )

    st.write("Salary Summary")

    st.dataframe(
        salary_df["normalized_salary"]
        .describe()
    )

else:
    st.warning("No salary data available.")

# --------------------------------
# DATA PREVIEW
# --------------------------------

st.subheader("📄 Dataset Preview")

st.dataframe(
    df.head(20)
)