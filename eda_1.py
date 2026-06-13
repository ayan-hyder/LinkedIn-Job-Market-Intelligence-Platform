import pandas as pd

df = pd.read_csv("postings.csv")

print("="*50)
print("DATASET INFORMATION")
print("="*50)

print("\nShape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nData Types:")
print(df.dtypes)

print("\nFirst 5 Rows:")
print(df.head())