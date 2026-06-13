import pandas as pd

df = pd.read_csv("postings.csv")

top_titles = (
    df["title"]
    .value_counts()
    .head(100)
    .index
)

df = df[
    df["title"].isin(top_titles)
]

print("Rows:", len(df))
print("Unique Titles:", df["title"].nunique())