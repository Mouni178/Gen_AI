import pandas as pd
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

a = pd.read_csv(BASE_DIR / "register_a.csv")
b = pd.read_csv(BASE_DIR / "register_b.csv")
key = pd.read_csv(BASE_DIR / "sample_key.csv")


def normalize_reference(value):
    if pd.isna(value):
        return None

    value = str(value).strip().upper()

    # Remove leading A/B prefix
    value = re.sub(r"^[AB]", "", value)

    return value.strip() or None


# Normalize registry references
a["normalized_ref"] = a["registry_ref"].apply(
    normalize_reference
)

b["normalized_ref"] = b["registry_ref"].apply(
    normalize_reference
)

# Remove missing references
a_valid = a.dropna(subset=["normalized_ref"])
b_valid = b.dropna(subset=["normalized_ref"])

# Generate registry-based candidates
registry_pairs = a_valid.merge(
    b_valid,
    on="normalized_ref",
    suffixes=("_a", "_b")
)

registry_pairs = registry_pairs[
    ["record_id_a", "record_id_b", "normalized_ref"]
]

registry_pairs = registry_pairs.drop_duplicates(
    subset=["record_id_a", "record_id_b"]
)

# Prepare ground truth
key_pairs = key[
    ["a_record_id", "b_record_id"]
].drop_duplicates()

# Identify recovered positive pairs
comparison = registry_pairs.merge(
    key_pairs,
    left_on=["record_id_a", "record_id_b"],
    right_on=["a_record_id", "b_record_id"],
    how="inner"
)

# Calculate metrics
total_positive = len(key_pairs)
recovered = len(comparison)

recall = (
    recovered / total_positive * 100
    if total_positive else 0
)

print("\n========== REGISTRY MATCHING RESULTS ==========")

print("Sample key rows:", len(key))
print("Unique positive pairs:", total_positive)

print("Registry candidates:", len(registry_pairs))

print("Registry recovered positives:", recovered)

print("Registry missed positives:", total_positive - recovered)

print(f"Registry-only recall: {recall:.2f}%")

print("\n========== COMPLETED ==========")