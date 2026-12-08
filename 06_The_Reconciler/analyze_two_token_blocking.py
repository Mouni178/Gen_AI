print("SCRIPT STARTED")
import pandas as pd
from collections import defaultdict, Counter
from src.normalize import normalize
import time


start = time.perf_counter()

# Load datasets
a = pd.read_csv("register_a.csv")
b = pd.read_csv("register_b.csv")
sample = pd.read_csv("sample_key.csv")

# Normalize company names
a["normalized_name"] = a["name"].apply(normalize)
b["normalized_name"] = b["name"].apply(normalize)

# Tokens that are not useful for company identification
stop_words = {
    "and", "the", "of", "company", "companies",
    "group", "international", "global",
    "ltd", "limited", "plc", "inc", "incorporated",
    "corp", "corporation", "llc", "gmbh",
    "sarl", "sa", "ag", "bv", "nv",
    "pte", "pty", "pvt", "private", "co"
}

# Count token frequencies in Register B
token_frequency = Counter()

for name in b["normalized_name"].dropna():
    tokens = set(name.split())

    for token in tokens:
        if len(token) >= 4 and token not in stop_words:
            token_frequency[token] += 1

# Ignore extremely common tokens
max_frequency = 500

# Build inverted index:
# token -> list of B record IDs
inverted_index = defaultdict(list)

for _, row in b.iterrows():

    tokens = set(row["normalized_name"].split())

    for token in tokens:

        if (
            len(token) >= 4
            and token not in stop_words
            and token_frequency[token] <= max_frequency
        ):
            inverted_index[token].append(row["record_id"])


# Two-token blocking
candidate_pairs = set()

for _, row in a.iterrows():

    a_id = row["record_id"]
    tokens = set(row["normalized_name"].split())

    shared_counts = Counter()

    for token in tokens:

        if (
            len(token) >= 4
            and token not in stop_words
            and token_frequency[token] <= max_frequency
        ):

            for b_id in inverted_index.get(token, []):
                shared_counts[b_id] += 1

    # Require at least two shared informative tokens
    for b_id, count in shared_counts.items():

        if count >= 2:
            candidate_pairs.add((a_id, b_id))


# Add exact normalized-name candidates
exact_matches = a.merge(
    b,
    on="normalized_name",
    suffixes=("_a", "_b")
)

for _, row in exact_matches.iterrows():
    candidate_pairs.add(
        (row["record_id_a"], row["record_id_b"])
    )


# Evaluate against known positive sample pairs
known_matches = sample.dropna(
    subset=["b_record_id"]
)

known_pairs = set(
    zip(
        known_matches["a_record_id"],
        known_matches["b_record_id"]
    )
)

found = candidate_pairs.intersection(known_pairs)
missed = known_pairs - candidate_pairs

recall = len(found) / len(known_pairs) if known_pairs else 0

elapsed = time.perf_counter() - start


# Results
print("\n========== TWO-TOKEN BLOCKING ==========")

print("Unique informative tokens:", len(token_frequency))
print("Maximum token frequency:", max_frequency)

print("Two-token + exact candidates:", len(candidate_pairs))

print("Known matching pairs:", len(known_pairs))
print("Known matches found:", len(found))
print("Known matches missed:", len(missed))
print(f"Candidate recall: {recall:.2%}")
print(f"Execution time: {elapsed:.2f} seconds")
print("SCRIPT COMPLETED")