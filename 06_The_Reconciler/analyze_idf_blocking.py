import pandas as pd
import math
import time

from collections import defaultdict, Counter
from src.normalize import normalize


# ==========================================
# 1. LOAD DATASETS
# ==========================================

total_start = time.perf_counter()

a = pd.read_csv("register_a.csv")
b = pd.read_csv("register_b.csv")
sample = pd.read_csv("sample_key.csv")

a["normalized_name"] = a["name"].fillna("").apply(normalize)
b["normalized_name"] = b["name"].fillna("").apply(normalize)

print("Datasets loaded.")


# ==========================================
# 2. CONFIGURATION
# ==========================================

stop_words = {
    "and", "the", "of", "company", "companies",
    "group", "international", "global",
    "ltd", "limited", "plc", "inc", "incorporated",
    "corp", "corporation", "llc", "gmbh",
    "sarl", "sa", "ag", "bv", "nv",
    "pte", "pty", "pvt", "private", "co"
}

# Number of informative tokens selected per company name.
top_k_values = [1, 2, 3, 4]


# ==========================================
# 3. COUNT TOKEN FREQUENCIES
# ==========================================

token_frequency = Counter()

for name in b["normalized_name"]:

    tokens = set(name.split())

    for token in tokens:

        if len(token) >= 4 and token not in stop_words:
            token_frequency[token] += 1


# ==========================================
# 4. CALCULATE IDF WEIGHTS
# ==========================================

N = len(b)

idf = {}

for token, frequency in token_frequency.items():

    idf[token] = math.log(
        (N + 1) / (frequency + 1)
    )


print("Unique informative tokens:", len(idf))


# ==========================================
# 5. BUILD EXACT-NAME CANDIDATES
# ==========================================

exact_pairs = set()

exact_merge = a[
    ["record_id", "normalized_name"]
].merge(
    b[["record_id", "normalized_name"]],
    on="normalized_name",
    suffixes=("_a", "_b")
)

for row in exact_merge.itertuples(index=False):

    if row.normalized_name:
        exact_pairs.add(
            (row.record_id_a, row.record_id_b)
        )


print("Exact candidates:", len(exact_pairs))


# ==========================================
# 6. BUILD TOKEN INDEX
# ==========================================

inverted_index = defaultdict(list)

for row in b[
    ["record_id", "normalized_name"]
].itertuples(index=False):

    tokens = set(row.normalized_name.split())

    for token in tokens:

        if token in idf:
            inverted_index[token].append(row.record_id)


# ==========================================
# 7. PREPARE KNOWN MATCHES
# ==========================================

known_matches = sample.dropna(
    subset=["b_record_id"]
)

known_pairs = set(
    zip(
        known_matches["a_record_id"],
        known_matches["b_record_id"]
    )
)

print("Known matching pairs:", len(known_pairs))


# ==========================================
# 8. TEST IDF-BASED BLOCKING
# ==========================================

print("\n========== IDF BLOCKING ==========")

for top_k in top_k_values:

    experiment_start = time.perf_counter()

    candidate_pairs = set(exact_pairs)

    for row in a[
        ["record_id", "normalized_name"]
    ].itertuples(index=False):

        a_id = row.record_id

        tokens = set(row.normalized_name.split())

        # Keep only informative tokens.
        informative_tokens = [
            token for token in tokens
            if token in idf
        ]

        # Sort by IDF: rarest tokens first.
        informative_tokens.sort(
            key=lambda token: idf[token],
            reverse=True
        )

        # Select the top K rarest tokens.
        selected_tokens = informative_tokens[:top_k]

        # Generate candidates.
        for token in selected_tokens:

            for b_id in inverted_index.get(token, []):

                candidate_pairs.add(
                    (a_id, b_id)
                )


    # ======================================
    # 9. EVALUATE CANDIDATE RECALL
    # ======================================

    found = candidate_pairs.intersection(
        known_pairs
    )

    missed = known_pairs - candidate_pairs

    recall = (
        len(found) / len(known_pairs)
        if known_pairs else 0
    )

    elapsed = time.perf_counter() - experiment_start


    # ======================================
    # 10. PRINT RESULTS
    # ======================================

    print("\n----------------------------------")

    print("Top K tokens:", top_k)

    print("Candidate pairs:", len(candidate_pairs))

    print("Known matches found:", len(found))

    print("Known matches missed:", len(missed))

    print(f"Candidate recall: {recall:.2%}")

    print(f"Execution time: {elapsed:.2f} seconds")


print("\nTotal execution time:",
      round(time.perf_counter() - total_start, 2),
      "seconds")

print("\nIDF experiment completed.")