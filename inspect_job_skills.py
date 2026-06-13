import pandas as pd

job_skills = pd.read_csv("jobs/job_skills.csv")

print("\nFIRST 10 ROWS\n")
print(job_skills.head(10))

print("\nSHAPE\n")
print(job_skills.shape)

print("\nCOLUMNS\n")
print(job_skills.columns.tolist())