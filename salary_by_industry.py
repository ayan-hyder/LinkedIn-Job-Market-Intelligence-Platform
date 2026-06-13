import pandas as pd

postings = pd.read_csv("postings.csv")
job_industries = pd.read_csv("jobs/job_industries.csv")
industries = pd.read_csv("mappings/industries.csv")

# Keep only needed columns
salary_df = postings[
    ["job_id", "normalized_salary"]
]

salary_df = salary_df.dropna()

# Merge datasets
merged = salary_df.merge(
    job_industries,
    on="job_id"
)

merged = merged.merge(
    industries,
    on="industry_id"
)

# Average salary by industry
result = (
    merged.groupby("industry_name")["normalized_salary"]
    .mean()
    .sort_values(ascending=False)
    .head(20)
)

print("\nTop 20 Highest Paying Industries\n")
print(result)