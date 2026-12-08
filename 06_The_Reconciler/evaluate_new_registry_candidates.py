import pandas as pd
import re
from pathlib import Path

from src.build_features import build_features
from src.main import prepare_records, match_score

BASE_DIR = Path(__file__).resolve().parent.parent


def normalize_reference(value):
    if pd.isna(value):
        return None

    value = str(value).strip().upper()
    value = re.sub(r"^[AB](?=\d+$)", "", value)

    return value or None


def make_pairs(df):
    return set(zip(df["a_record_id"], df["b_record_id"]))


def main():

    print("Loading datasets...")

    a = pd.read_csv(BASE_DIR / "register_a.csv", dtype=str)
    b = pd.read_csv(BASE_DIR / "register_b.csv", dtype=str)

    existing = pd.read_csv(BASE_DIR / "candidate_pairs.csv", dtype=str)
    key = pd.read_csv(BASE_DIR / "sample_key.csv", dtype=str)

    # Normalize registry references
    a["normalized_ref"] = a["registry_ref"].apply(normalize_reference)
    b["normalized_ref"] = b["registry_ref"].apply(normalize_reference)

    # Count reference occurrences in both registers
    a_ref_counts = a["normalized_ref"].value_counts()
    b_ref_counts = b["normalized_ref"].value_counts()

    # Generate registry-based candidates
    a_valid = a.dropna(subset=["normalized_ref"])
    b_valid = b.dropna(subset=["normalized_ref"])

    registry = a_valid.merge(
        b_valid,
        on="normalized_ref",
        suffixes=("_a", "_b")
    )

    registry = registry[
        ["record_id_a", "record_id_b", "normalized_ref"]
    ].drop_duplicates()

    registry = registry.drop(
        columns=["normalized_ref"]
    )

    registry.columns = ["a_record_id", "b_record_id"]

    # Identify candidates not already generated
    registry_set = make_pairs(registry)
    existing_set = make_pairs(existing)
    key_set = make_pairs(key)

    new_candidates = sorted(registry_set - existing_set)

    print("\nNew registry candidates:", len(new_candidates))

    # Prepare record lookups
    a_lookup = a.set_index("record_id")
    b_lookup = b.set_index("record_id")

    a_records = prepare_records(a)
    b_records = prepare_records(b)

    results = []

    print("\nEvaluating candidate quality...")

    for a_id, b_id in new_candidates:

        if a_id not in a_lookup.index or b_id not in b_lookup.index:
            continue

        ar = a_lookup.loc[a_id]
        br = b_lookup.loc[b_id]

        # Calculate matching features
        features = build_features(ar, br)

        # Existing matching score
        score = match_score(
            a_records[a_id],
            b_records[b_id]
        )

        # Check whether the registry reference is unique in both registers
        ref_a = ar["normalized_ref"]
        ref_b = br["normalized_ref"]

        unique_ref_match = (
            pd.notna(ref_a)
            and pd.notna(ref_b)
            and ref_a == ref_b
            and a_ref_counts.get(ref_a, 0) == 1
            and b_ref_counts.get(ref_b, 0) == 1
        )

        # Revised prediction rule
        predicted_match = (
            score >= 90 or unique_ref_match
        )

        # Categorize candidates
        if unique_ref_match or score >= 90:
            category = "Strong"
        elif score >= 75:
            category = "Review"
        else:
            category = "Weak"

        results.append({
            "a_record_id": a_id,
            "b_record_id": b_id,
            **features,
            "match_score": score,
            "unique_ref_match": unique_ref_match,
            "category": category,
            "predicted_match": predicted_match,
            "known_positive": (a_id, b_id) in key_set
        })

    result = pd.DataFrame(results)

    output_path = BASE_DIR / "new_registry_candidate_evaluation.csv"

    result.to_csv(output_path, index=False)

    print("\n========== REVISED EVALUATION ==========")

    print("Candidates evaluated:", len(result))

    print("\nCategory distribution:")
    print(result["category"].value_counts())

    print("\nUnique registry-reference matches:")
    print(result["unique_ref_match"].sum())

    print("\nPredicted matches:")
    print(result["predicted_match"].sum())

    print("\nKnown positive pairs recovered:")
    print(result["known_positive"].sum())

    print("\nKnown positive pairs recovered by unique reference:")
    print(
        result[
            result["unique_ref_match"] & result["known_positive"]
        ].shape[0]
    )

    print("\nKnown positive pairs by category:")
    print(
        result.groupby("category")["known_positive"].sum()
    )

    print("\nSaved:", output_path)

    print("\n========== COMPLETED ==========")


if __name__ == "__main__":
    main()