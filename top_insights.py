import pandas as pd

df = pd.read_csv("postings.csv")

print("\nTOP 10 JOB TITLES")
print(df['title'].value_counts().head(10))

print("\nTOP 10 LOCATIONS")
print(df['location'].value_counts().head(10))

print("\nTOP 10 COMPANIES")
print(df['company_name'].value_counts().head(10))

print("\nWORK TYPES")
print(df['formatted_work_type'].value_counts())