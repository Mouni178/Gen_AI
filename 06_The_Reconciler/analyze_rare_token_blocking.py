import pandas as pd
from collections import defaultdict, Counter
from src.normalize import normalize
from time import perf_counter


# ==========================================
# 1. LOAD DATA
# ==========================================

start = perf_counter()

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

thresholds = [50, 100, 200, 500]


# ==========================================
# 3. COUNT TOKEN FREQUENCIES
# ==========================================

token_frequency = Counter()

for name in b["normalized_name"]:

    tokens = set(name.split())

    for token in tokens:

        if len(token) >= 4 and token not in stop_words:
            token_frequency[token] += 1


print("Unique informative tokens:", len(token_frequency))


# ==========================================
# 4. BUILD EXACT-NAME CANDIDATES
# ==========================================

exact_pairs = set()

exact_merge = a[["record_id", "normalized_name"]].merge(
    b[["record_id", "normalized_name"]],
    on="normalized_name",
    suffixes=("_a", "_b")
)

for row in exact_merge.itertuples(index=False):

    if row.normalized_name:
        exact_pairs.add((row.record_id_a, row.record_id_b))


print("Exact candidates:", len(exact_pairs))


# ==========================================
# 5. BUILD TOKEN INDEX
# ==========================================

# Store each token's B record IDs.
inverted_index = defaultdict(list)

for row in b[["record_id", "normalized_name"]].itertuples(index=False):

    tokens = set(row.normalized_name.split())

    for token in tokens:

        if len(token) >= 4 and token not in stop_words:
            inverted_index[token].append(row.record_id)


# ==========================================
# 6. TEST DIFFERENT THRESHOLDS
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

print("\n========== RARE TOKEN BLOCKING ==========")

print("Known matching pairs:", len(known_pairs))

for max_frequency in thresholds:

    experiment_start = perf_counter()

    candidate_pairs = set(exact_pairs)

    # Generate candidates using rare tokens.
    for row in a[["record_id", "normalized_name"]].itertuples(index=False):

        a_id = row.record_id
        tokens = set(row.normalized_name.split())

        for token in tokens:

            if (
                len(token) >= 4
                and token not in stop_words
                and token_frequency[token] <= max_frequency
            ):

                for b_id in inverted_index.get(token, []):
                    candidate_pairs.add((a_id, b_id))


    # Evaluate candidate recall.
    found = candidate_pairs.intersection(known_pairs)
    missed = known_pairs - candidate_pairs

    recall = (
        len(found) / len(known_pairs)
        if known_pairs else 0
    )

    elapsed = perf_counter() - experiment_start

    print("\n----------------------------------")
    print("Maximum token frequency:", max_frequency)
    print("Candidate pairs:", len(candidate_pairs))
    print("Known matches found:", len(found))
    print("Known matches missed:", len(missed))
    print(f"Candidate recall: {recall:.2%}")
    print(f"Execution time: {elapsed:.2f} seconds")


print("\nTotal execution time:", round(perf_counter() - start, 2), "seconds")
print("\nExperiment completed.")