import pandas as pd

df = pd.read_csv("postings.csv")

skills_column = df["skills_desc"].fillna("")

skills = [
    "python",
    "sql",
    "aws",
    "docker",
    "kubernetes",
    "power bi",
    "tableau",
    "machine learning",
    "excel",
    "java"
]

print("\nTop Skill Demand:\n")

for skill in skills:

    count = skills_column.str.lower().str.contains(
        skill,
        na=False
    ).sum()

    print(f"{skill}: {count}")