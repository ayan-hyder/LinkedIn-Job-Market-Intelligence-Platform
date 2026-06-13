import pandas as pd

job_skills = pd.read_csv("jobs/job_skills.csv")
skills = pd.read_csv("mappings/skills.csv")

merged = job_skills.merge(
    skills,
    on="skill_abr"
)

print("\nTop 20 Skill Categories\n")

print(
    merged["skill_name"]
    .value_counts()
    .head(20)
)