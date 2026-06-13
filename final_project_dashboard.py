import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="LinkedIn Job Market Intelligence Platform",
    layout="wide"
)

st.title("🚀 LinkedIn Job Market Intelligence Platform")

# =========================
# LOAD DATA
# =========================

postings = pd.read_csv("postings.csv")

job_skills = pd.read_csv("jobs/job_skills.csv")
skills = pd.read_csv("mappings/skills.csv")

job_industries = pd.read_csv("jobs/job_industries.csv")
industries = pd.read_csv("mappings/industries.csv")

# =========================
# OVERVIEW
# =========================

st.header("Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Jobs",
    len(postings)
)

col2.metric(
    "Companies",
    postings["company_name"].nunique()
)

col3.metric(
    "Locations",
    postings["location"].nunique()
)

st.subheader("Top Job Titles")

st.bar_chart(
    postings["title"]
    .value_counts()
    .head(10)
)

# =========================
# INDUSTRY INTELLIGENCE
# =========================

st.header("Industry Intelligence")

industry_df = job_skills.merge(
    skills,
    on="skill_abr"
)

industry_df = industry_df.merge(
    job_industries,
    on="job_id"
)

industry_df = industry_df.merge(
    industries,
    on="industry_id"
)

industry = st.selectbox(
    "Select Industry",
    sorted(
        industry_df["industry_name"]
        .dropna()
        .unique()
    )
)

temp = industry_df[
    industry_df["industry_name"] == industry
]

st.subheader(
    f"Top Skills in {industry}"
)

st.bar_chart(
    temp["skill_name"]
    .value_counts()
    .head(10)
)

# =========================
# JOB FUNCTION INTELLIGENCE
# =========================

st.header("Job Function Intelligence")

st.bar_chart(
    industry_df["skill_name"]
    .value_counts()
    .head(15)
)

# =========================
# SALARY INTELLIGENCE
# =========================

st.header("Salary Intelligence")

salary_df = postings[
    ["job_id", "normalized_salary"]
].dropna()

salary_df = salary_df.merge(
    job_industries,
    on="job_id"
)

salary_df = salary_df.merge(
    industries,
    on="industry_id"
)

top_paying = (
    salary_df.groupby("industry_name")["normalized_salary"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

st.subheader("Top Paying Industries")

st.bar_chart(top_paying)
# =========================
# JOB SEARCH EXPLORER
# =========================

st.header("Job Search Explorer")

search = st.text_input(
    "Search Job Title"
)

if search:

    results = postings[
        postings["title"]
        .str.contains(
            search,
            case=False,
            na=False
        )
    ]

    st.write(
        f"Found {len(results)} jobs"
    )

    st.dataframe(
        results[
            [
                "title",
                "company_name",
                "location",
                "formatted_work_type"
            ]
        ]
    )