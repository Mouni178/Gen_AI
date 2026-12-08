import pandas as pd

# Load datasets
df_a = pd.read_csv("register_a.csv")
df_b = pd.read_csv("register_b.csv")
sample = pd.read_csv("sample_key.csv")

# Select A records with multiple B matches
a_counts = sample.groupby("a_record_id")["b_record_id"].nunique()

multiple_matches = a_counts[a_counts > 1].index

# Select one example
example_a_id = multiple_matches[0]

print("\nA RECORD ID:", example_a_id)

# Get corresponding A record
a_record = df_a[df_a["record_id"] == example_a_id]

print("\nREGISTER A RECORD:")
print(a_record.to_string(index=False))

# Get all labelled B IDs
b_ids = sample[
    sample["a_record_id"] == example_a_id
]["b_record_id"].dropna()

print("\nMATCHING B RECORDS:")

for b_id in b_ids:
    b_record = df_b[df_b["record_id"] == b_id]

    print("\nB RECORD ID:", b_id)
    print(b_record.to_string(index=False))
print("\nA RECORD:")
print(
    a_record[
        ["record_id", "name", "jurisdiction", "city", "incorporated"]
    ].to_string(index=False)
)

print("\nMATCHING B RECORDS:")

for b_id in b_ids:
    b_record = df_b[df_b["record_id"] == b_id]

    print(
        b_record[
            ["record_id", "name", "jurisdiction", "city", "incorporated"]
        ].to_string(index=False)
    )