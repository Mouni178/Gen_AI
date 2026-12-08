import pandas as pd
from collections import Counter
from src.normalize import normalize

a = pd.read_csv("register_a.csv")
b = pd.read_csv("register_b.csv")

a["normalized_name"] = a["name"].apply(normalize)
b["normalized_name"] = b["name"].apply(normalize)

stop_words = {
    "and", "the", "of", "company", "companies",
    "group", "international", "global",
    "ltd", "limited", "plc", "inc", "incorporated",
    "corp", "corporation", "llc", "gmbh",
    "sarl", "sa", "ag", "bv", "nv",
    "pte", "pty", "pvt", "private", "co"
}

token_counts = Counter()

for name in b["normalized_name"].dropna():

    for token in set(name.split()):

        if len(token) >= 4 and token not in stop_words:
            token_counts[token] += 1

print("\n========== TOKEN FREQUENCY ==========")

print("Unique informative tokens:", len(token_counts))

print("\nTop 20 most frequent tokens:")

for token, count in token_counts.most_common(20):
    print(f"{token:20} {count}")