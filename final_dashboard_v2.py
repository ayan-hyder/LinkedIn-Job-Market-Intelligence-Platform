import streamlit as st
import pandas as pd

st.title("Industry Intelligence")

job_skills = pd.read_csv("jobs/job_skills.csv")
skills = pd.read_csv("mappings/skills.csv")

job_industries = pd.read_csv("jobs/job_industries.csv")
industries = pd.read_csv("mappings/industries.csv")

df = job_skills.merge(
    skills,
    on="skill_abr"
)

df = df.merge(
    job_industries,
    on="job_id"
)

df = df.merge(
    industries,
    on="industry_id"
)

industry = st.selectbox(
    "Select Industry",
    sorted(
        df["industry_name"]
        .dropna()
        .unique()
    )
)


temp = df[
    df["industry_name"] == industry
]

st.subheader(
    f"Top Skills in {industry}"
)

top_skills = (
    temp["skill_name"]
    .value_counts()
    .head(10)
)

st.bar_chart(top_skills)