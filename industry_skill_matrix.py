import pandas as pd

# Load files
job_skills = pd.read_csv("jobs/job_skills.csv")
skills = pd.read_csv("mappings/skills.csv")

job_industries = pd.read_csv("jobs/job_industries.csv")
industries = pd.read_csv("mappings/industries.csv")

# Merge everything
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

# Top 10 industries
top_industries = (
    df["industry_name"]
    .value_counts()
    .head(10)
    .index
)

# Show top 5 skill categories in each industry
for industry in top_industries:

    print("\n" + "=" * 60)
    print(industry)
    print("=" * 60)

    temp = df[
        df["industry_name"] == industry
    ]

    print(
        temp["skill_name"]
        .value_counts()
        .head(5)
    )