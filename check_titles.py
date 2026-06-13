import pandas as pd

df = pd.read_csv("postings.csv")

print(
    df["title"].nunique()
)