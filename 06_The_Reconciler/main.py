import pandas as pd
import sys
import time
import re

from rapidfuzz import fuzz
from src.normalize import normalize
from src.optimize_candidates import generate_candidates


def clean(value):
    if pd.isna(value):
        return ""

    return normalize(str(value))


def normalize_reference(value):
    if pd.isna(value):
        return None

    value = str(value).strip().upper()

    # Remove leading A or B only when followed by digits
    value = re.sub(r"^[AB](?=\d+$)", "", value)

    return value or None


def prepare_records(df):
    records = {}

    for row in df.itertuples(index=False):
        records[row.record_id] = {
            "name": clean(row.name),
            "jurisdiction": clean(row.jurisdiction),
            "city": clean(row.city),
            "address": clean(row.address_line)
        }

    return records


def match_score(a, b):

    name_score = fuzz.token_sort_ratio(
        a["name"],
        b["name"]
    )

    score = name_score

    if a["jurisdiction"] and b["jurisdiction"]:
        if a["jurisdiction"] == b["jurisdiction"]:
            score += 5
        else:
            score -= 15

    if a["city"] and b["city"]:
        city_score = fuzz.ratio(
            a["city"],
            b["city"]
        )

        if city_score >= 90:
            score += 5
        elif city_score < 50:
            score -= 5

    if a["address"] and b["address"]:
        address_score = fuzz.token_set_ratio(
            a["address"],
            b["address"]
        )

        if address_score >= 90:
            score += 5
        elif address_score < 30:
            score -= 5

    return score


def main():

    total_start = time.perf_counter()

    if len(sys.argv) != 4:
        print(
            "Usage: python -m src.main "
            "register_a.csv register_b.csv matches.csv"
        )
        sys.exit(1)

    a_path, b_path, output_path = sys.argv[1:]

    print("Loading datasets...")

    a = pd.read_csv(a_path, dtype=str)
    b = pd.read_csv(b_path, dtype=str)

    # Normalize company names
    a["normalized_name"] = a["name"].fillna("").apply(normalize)
    b["normalized_name"] = b["name"].fillna("").apply(normalize)

    # Normalize registry references
    a["normalized_ref"] = a["registry_ref"].apply(
        normalize_reference
    )

    b["normalized_ref"] = b["registry_ref"].apply(
        normalize_reference
    )

    print("Preparing records...")

    preparation_start = time.perf_counter()

    a_records = prepare_records(a)
    b_records = prepare_records(b)

    a_ref_counts = a["normalized_ref"].value_counts()
    b_ref_counts = b["normalized_ref"].value_counts()

    a_ref_map = a.set_index("record_id")["normalized_ref"].to_dict()
    b_ref_map = b.set_index("record_id")["normalized_ref"].to_dict()

    preparation_time = time.perf_counter() - preparation_start

    # Generate existing candidates
    print("Generating candidates...")

    candidate_start = time.perf_counter()

    candidates = set(generate_candidates(
        a,
        b,
        max_frequency=100
    ))

    existing_candidate_count = len(candidates)

    # Generate registry-reference candidates
    a_valid = a.dropna(subset=["normalized_ref"])
    b_valid = b.dropna(subset=["normalized_ref"])

    registry_pairs = a_valid.merge(
        b_valid,
        on="normalized_ref",
        suffixes=("_a", "_b")
    )

    registry_candidates = set(zip(
        registry_pairs["record_id_a"],
        registry_pairs["record_id_b"]
    ))

    # Combine both candidate-generation methods
    candidates.update(registry_candidates)

    candidate_time = time.perf_counter() - candidate_start

    print("Existing candidates:", existing_candidate_count)
    print("Registry candidates:", len(registry_candidates))
    print("Combined unique candidates:", len(candidates))

    # Score candidates
    print("Scoring candidates...")

    scoring_start = time.perf_counter()

    matches = []
    unique_reference_matches = 0
    name_score_matches = 0

    for a_id, b_id in candidates:

        ar = a_records.get(a_id)
        br = b_records.get(b_id)

        if ar is None or br is None:
            continue

        score = match_score(ar, br)

        ref_a = a_ref_map.get(a_id)
        ref_b = b_ref_map.get(b_id)

        unique_ref_match = (
            ref_a is not None
            and ref_b is not None
            and ref_a == ref_b
            and a_ref_counts.get(ref_a, 0) == 1
            and b_ref_counts.get(ref_b, 0) == 1
        )

        if unique_ref_match:
            unique_reference_matches += 1

        if score >= 90:
            name_score_matches += 1

        if unique_ref_match or score >= 90:
            matches.append((a_id, b_id))

    scoring_time = time.perf_counter() - scoring_start

    # Save results
    print("Saving results...")

    result = pd.DataFrame(
        sorted(set(matches)),
        columns=["a_record_id", "b_record_id"]
    )

    result.to_csv(
        output_path,
        index=False,
        header=False
    )

    total_time = time.perf_counter() - total_start

    print("\n=========== MATCHING COMPLETED ===========")

    print("Existing candidates:", existing_candidate_count)
    print("Registry candidates:", len(registry_candidates))
    print("Combined candidates:", len(candidates))

    print("Unique reference matches:", unique_reference_matches)
    print("Name-score matches:", name_score_matches)
    print("Final predicted matches:", len(result))

    print("Record preparation:", round(preparation_time, 2), "seconds")
    print("Candidate generation:", round(candidate_time, 2), "seconds")
    print("Candidate scoring:", round(scoring_time, 2), "seconds")
    print("Total runtime:", round(total_time, 2), "seconds")

    print("Output:", output_path)


if __name__ == "__main__":
    main()