import pandas as pd
from rapidfuzz import fuzz
from src.normalize import normalize

# Load datasets
a = pd.read_csv("register_a.csv")
b = pd.read_csv("register_b.csv")
sample = pd.read_csv("sample_key.csv")

# Keep known matching pairs
matches = sample.dropna(subset=["b_record_id"]).copy()

# Retrieve company names
matches = matches.merge(
    a[["record_id", "name"]],
    left_on="a_record_id",
    right_on="record_id"
).rename(columns={"name": "name_a"})

matches = matches.merge(
    b[["record_id", "name"]],
    left_on="b_record_id",
    right_on="record_id"
).rename(columns={"name": "name_b"})

# Normalize names
matches["name_a_norm"] = matches["name_a"].apply(normalize)
matches["name_b_norm"] = matches["name_b"].apply(normalize)

# Calculate similarity
matches["ratio"] = matches.apply(
    lambda r: fuzz.ratio(r["name_a_norm"], r["name_b_norm"]),
    axis=1
)

matches["token_sort"] = matches.apply(
    lambda r: fuzz.token_sort_ratio(r["name_a_norm"], r["name_b_norm"]),
    axis=1
)

matches["token_set"] = matches.apply(
    lambda r: fuzz.token_set_ratio(r["name_a_norm"], r["name_b_norm"]),
    axis=1
)

# Summary
print("\n========== FUZZY MATCHING SUMMARY ==========")

print("Known matching pairs:", len(matches))

print("\nAverage similarity:")
print(matches[["ratio", "token_sort", "token_set"]].mean().round(2))

print("\nMinimum similarity:")
print(matches[["ratio", "token_sort", "token_set"]].min().round(2))

print("\n25th percentile:")
print(matches[["ratio", "token_sort", "token_set"]].quantile(0.25).round(2))

print("\nMedian similarity:")
print(matches[["ratio", "token_sort", "token_set"]].median().round(2))

# Inspect lowest-scoring matches
print("\n========== 10 LOWEST RATIO MATCHES ==========")

print(
    matches.nsmallest(10, "ratio")[
        ["a_record_id", "b_record_id", "name_a", "name_b", "ratio"]
    ].to_string(index=False)
)