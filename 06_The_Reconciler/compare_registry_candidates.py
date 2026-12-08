import pandas as pd
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Load datasets
a = pd.read_csv(BASE_DIR / "register_a.csv")
b = pd.read_csv(BASE_DIR / "register_b.csv")
key = pd.read_csv(BASE_DIR / "sample_key.csv")
existing = pd.read_csv(BASE_DIR / "candidate_pairs.csv")


# Normalize registry references
def normalize_reference(value):
    if pd.isna(value):
        return None

    value = str(value).strip().upper()
    value = re.sub(r"^[AB]", "", value)

    return value.strip() or None


a["normalized_ref"] = a["registry_ref"].apply(
    normalize_reference
)

b["normalized_ref"] = b["registry_ref"].apply(
    normalize_reference
)


# Generate registry candidates
a_valid = a.dropna(subset=["normalized_ref"])
b_valid = b.dropna(subset=["normalized_ref"])

registry = a_valid.merge(
    b_valid,
    on="normalized_ref",
    suffixes=("_a", "_b")
)

registry = registry[
    ["record_id_a", "record_id_b"]
].drop_duplicates()

registry.columns = ["a_record_id", "b_record_id"]


# Convert pairs into sets
def make_pairs(df):
    return set(
        zip(df["a_record_id"], df["b_record_id"])
    )


registry_set = make_pairs(registry)
existing_set = make_pairs(existing)
key_set = make_pairs(key)


# Compare candidate sets
overlap = registry_set & existing_set
new_registry = registry_set - existing_set

combined = registry_set | existing_set

# Evaluate positive matches
registry_correct = registry_set & key_set
existing_correct = existing_set & key_set
new_correct = new_registry & key_set
combined_correct = combined & key_set


# Results
print("\n========== REGISTRY VS EXISTING CANDIDATES ==========")

print("Ground truth pairs:", len(key_set))

print("\nExisting candidates:", len(existing_set))
print("Registry candidates:", len(registry_set))

print("\nRegistry candidates already existing:", len(overlap))
print("New registry candidates:", len(new_registry))

print("\n========== POSITIVE MATCH RECOVERY ==========")

print("Existing correct matches:", len(existing_correct))
print("Registry correct matches:", len(registry_correct))
print("New correct matches:", len(new_correct))
print("Combined correct matches:", len(combined_correct))

print("\n========== RECALL COMPARISON ==========")

baseline_recall = len(existing_correct) / len(key_set) * 100
combined_recall = len(combined_correct) / len(key_set) * 100

print(f"Existing recall: {baseline_recall:.2f}%")
print(f"Combined recall: {combined_recall:.2f}%")

print(
    f"Recall improvement: "
    f"{combined_recall - baseline_recall:.2f} percentage points"
)

print("\n========== COMPLETED ==========")