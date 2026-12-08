import pandas as pd
from src.normalize import normalize

df_a = pd.read_csv("register_a.csv")
df_b = pd.read_csv("register_b.csv")

df = pd.concat([
    df_a[["record_id", "name"]],
    df_b[["record_id", "name"]]
])

df["normalized_name"] = df["name"].apply(normalize)

# Find normalized names shared by different original names
groups = df.groupby("normalized_name")["name"].nunique()

collisions = groups[groups > 1]

print("Different original names sharing normalized names:",
      len(collisions))

print("\nTop 20 examples:")

for normalized_name in collisions.head(20).index:

    print("\nNormalized:", normalized_name)

    print(
        df[df["normalized_name"] == normalized_name]["name"]
        .drop_duplicates()
        .to_string(index=False)
    )
print("\nTotal collisions:", len(collisions))

print("\nFirst 5 examples:")

for normalized_name in collisions.head(5).index:
    print("\nNormalized:", normalized_name)
    print(
        df[df["normalized_name"] == normalized_name]["name"]
        .drop_duplicates()
        .tolist()
    )