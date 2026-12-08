import pandas as pd
from collections import defaultdict
from src.normalize import normalize

# Load datasets
a = pd.read_csv("register_a.csv")
b = pd.read_csv("register_b.csv")
sample = pd.read_csv("sample_key.csv")

# Remove empty names
a = a.dropna(subset=["name"]).copy()
b = b.dropna(subset=["name"]).copy()

# Normalize names
a["normalized_name"] = a["name"].apply(normalize)
b["normalized_name"] = b["name"].apply(normalize)

# Words that should not independently generate candidates
stop_words = {
    "and", "the", "of", "company", "companies",
    "group", "international", "global",
    "ltd", "limited", "plc", "inc", "incorporated",
    "corp", "corporation", "llc", "gmbh",
    "sarl", "sa", "ag", "bv", "nv",
    "pte", "pty", "pvt", "private",
    "co", "kk", "kabushiki", "kaisha"
}

def get_tokens(name):
    return {
        word
        for word in name.split()
        if len(word) >= 4 and word not in stop_words
    }

# Build inverted index for Register B
token_index = defaultdict(set)

for _, row in b.iterrows():

    tokens = get_tokens(row["normalized_name"])

    for token in tokens:
        token_index[token].add(row["record_id"])

# Ignore very common tokens
max_frequency = 500

token_index = {
    token: ids
    for token, ids in token_index.items()
    if len(ids) <= max_frequency
}

# Generate candidate pairs
candidate_pairs = set()

for _, row in a.iterrows():

    a_id = row["record_id"]
    tokens = get_tokens(row["normalized_name"])

    for token in tokens:

        for b_id in token_index.get(token, []):
            candidate_pairs.add((a_id, b_id))

# Exact-name candidate pairs
exact_pairs = set(
    zip(
        *[
            merged["record_id_a"],
            merged["record_id_b"]
        ]
    )
) if False else set()

exact_merge = a.merge(
    b,
    on="normalized_name",
    suffixes=("_a", "_b")
)

exact_pairs = set(
    zip(
        exact_merge["record_id_a"],
        exact_merge["record_id_b"]
    )
)

# Combine both blocking strategies
candidate_pairs.update(exact_pairs)

# Evaluate against known positive matches
truth = sample.dropna(subset=["b_record_id"])

true_pairs = set(
    zip(
        truth["a_record_id"],
        truth["b_record_id"]
    )
)

found = true_pairs.intersection(candidate_pairs)

print("\n========== TOKEN BLOCKING RESULTS ==========")

print("Exact blocking candidates:", len(exact_pairs))
print("Combined candidate pairs:", len(candidate_pairs))
print("Known matching pairs:", len(true_pairs))
print("Known matches found:", len(found))
print("Known matches missed:", len(true_pairs) - len(found))

recall = len(found) / len(true_pairs) * 100

print("Candidate recall:", round(recall, 2), "%")