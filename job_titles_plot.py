import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("postings.csv")

top_jobs = df['title'].value_counts().head(10)

plt.figure(figsize=(12,6))

top_jobs.plot(kind='bar')

plt.title("Top 10 Job Titles")
plt.xlabel("Job Title")
plt.ylabel("Count")

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()