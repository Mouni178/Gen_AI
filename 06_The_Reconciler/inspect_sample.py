import pandas as pd

# Load sample key
sample = pd.read_csv("sample_key.csv")

print("\n========== SAMPLE KEY ==========")

print("Shape:", sample.shape)

print("\nColumns:")
print(sample.columns.tolist())

print("\nFirst 15 rows:")
print(sample.head(15).to_string(index=False))

print("\nMissing values:")
print(sample.isnull().sum())

print("\nDuplicate rows:")
print(sample.duplicated().sum())

print("\nUnique values per column:")
print(sample.nunique())