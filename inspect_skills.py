import pandas as pd

skills = pd.read_csv("mappings/skills.csv")

print("\nFIRST 10 ROWS\n")
print(skills.head(10))

print("\nSHAPE\n")
print(skills.shape)

print("\nCOLUMNS\n")
print(skills.columns.tolist())