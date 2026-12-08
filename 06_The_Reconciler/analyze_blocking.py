import pandas as pd
from src.normalize import normalize

# Load datasets
a = pd.read_csv("register_a.csv")
b = pd.read_csv("register_b.csv")

# Normalize names
a["normalized_name"] = a["name"].apply(normalize)
b["normalized_name"] = b["name"].apply(normalize)

# Remove empty names
a = a[a["normalized_name"] != ""]
b = b[b["normalized_name"] != ""]

# Exact name blocking
candidates = a.merge(
    b,
    on="normalized_name",
    suffixes=("_a", "_b")
)

print("\n========== BLOCKING RESULTS ==========")

print("Register A records:", len(a))
print("Register B records:", len(b))

print("Candidate pairs generated:", len(candidates))

print(
    "Reduction in comparisons:",
    round(
        (1 - len(candidates) / (len(a) * len(b))) * 100,
        4
    ),
    "%"
)