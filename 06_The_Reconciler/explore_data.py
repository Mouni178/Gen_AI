import pandas as pd

# Load datasets
register_a = pd.read_csv("register_a.csv")
register_b = pd.read_csv("register_b.csv")
sample_key = pd.read_csv("sample_key.csv")

# Display dataset dimensions
print("Register A:", register_a.shape)
print("Register B:", register_b.shape)
print("Sample Key:", sample_key.shape)

# Display column names
print("\nRegister A Columns:")
print(register_a.columns.tolist())

print("\nRegister B Columns:")
print(register_b.columns.tolist())

print("\nSample Key Columns:")
print(sample_key.columns.tolist())

# Display first 10 records
print("\nRegister A:")
print(register_a.head(10))

print("\nRegister B:")
print(register_b.head(10))

print("\nSample Key:")
print(sample_key.head(10))

# Check missing values
print("\nMissing values in Register A:")
print(register_a.isnull().sum())

print("\nMissing values in Register B:")
print(register_b.isnull().sum())