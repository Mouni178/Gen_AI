import pandas as pd
from collections import defaultdict, Counter

def generate_candidates(a, b, max_frequency=100):
    frequency = Counter()

    for name in b["normalized_name"]:
        tokens = set(name.split())
        for token in tokens:
            if len(token) >= 4:
                frequency[token] += 1

    index = defaultdict(list)

    for row in b.itertuples():
        for token in set(row.normalized_name.split()):
            if len(token) >= 4 and frequency[token] <= max_frequency:
                index[token].append(row.record_id)

    candidates = set()

    exact = a.merge(b, on="normalized_name", suffixes=("_a", "_b"))

    for row in exact.itertuples():
        if row.normalized_name:
            candidates.add((row.record_id_a, row.record_id_b))

    for row in a.itertuples():
        tokens = set(row.normalized_name.split())

        for token in tokens:
            if len(token) >= 4 and frequency[token] <= max_frequency:
                for b_id in index.get(token, []):
                    candidates.add((row.record_id, b_id))

    return candidates