import pandas as pd

job_industries = pd.read_csv(
    "jobs/job_industries.csv"
)

industries = pd.read_csv(
    "mappings/industries.csv"
)

merged = job_industries.merge(
    industries,
    on="industry_id"
)

print("\nTop 20 Industries\n")

print(
    merged["industry_name"]
    .value_counts()
    .head(20)
)