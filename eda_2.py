import pandas as pd

df = pd.read_csv("postings.csv")

print("\nTop 20 Job Titles")

print(
    df['title']
    .value_counts()
    .head(20)
)