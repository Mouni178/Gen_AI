import pandas as pd
from src.normalize import normalize

# Load datasets
a = pd.read_csv("register_a.csv")
b = pd.read_csv("register_b.csv")
sample = pd.read_csv("sample_key.csv")

# Keep known positive matches
truth = sample.dropna(subset=["b_record_id"]).copy()

# Retrieve original company names
truth = truth.merge(
    a[["record_id", "name"]],
    left_on="a_record_id",
    right_on="record_id"
).rename(columns={"name": "name_a"})

truth = truth.merge(
    b[["record_id", "name"]],
    left_on="b_record_id",
    right_on="record_id"
).rename(columns={"name": "name_b"})

# Normalize both names
truth["normalized_a"] = truth["name_a"].apply(normalize)
truth["normalized_b"] = truth["name_b"].apply(normalize)

# Check exact normalized-name matches
truth["exact_match"] = (
    truth["normalized_a"] == truth["normalized_b"]
)

# Calculate recall
total_matches = len(truth)
found_matches = truth["exact_match"].sum()

recall = found_matches / total_matches * 100

print("\n========== EXACT BLOCKING EVALUATION ==========")

print("Known matching pairs:", total_matches)
print("Found by exact blocking:", found_matches)
print("Missed matching pairs:", total_matches - found_matches)

print("Candidate recall:", round(recall, 2), "%")

# Inspect missed matches
missed = truth[~truth["exact_match"]]

print("\n========== MISSED MATCH EXAMPLES ==========")

print(
    missed[
        ["name_a", "name_b"]
    ].head(10).to_string(index=False)
)