import pandas as pd
from src.normalize import normalize

a = pd.read_csv("register_a.csv")
b = pd.read_csv("register_b.csv")
sample = pd.read_csv("sample_key.csv")

a["normalized_name"] = a["name"].fillna("").apply(normalize)
b["normalized_name"] = b["name"].fillna("").apply(normalize)

known = sample.dropna(subset=["b_record_id"])

a_lookup = a.set_index("record_id")
b_lookup = b.set_index("record_id")

exact_pairs = set()

merged = a.merge(
    b,
    on="normalized_name",
    suffixes=("_a", "_b")
)

for row in merged.itertuples():
    if row.normalized_name:
        exact_pairs.add((row.record_id_a, row.record_id_b))

missed = []

for row in known.itertuples():
    pair = (row.a_record_id, row.b_record_id)

    if pair not in exact_pairs:
        if row.a_record_id not in a_lookup.index:
            continue

        if row.b_record_id not in b_lookup.index:
            continue

        ar = a_lookup.loc[row.a_record_id]
        br = b_lookup.loc[row.b_record_id]

        missed.append({
            "a_id": row.a_record_id,
            "b_id": row.b_record_id,
            "a_name": ar["name"],
            "b_name": br["name"],
            "a_normalized": ar["normalized_name"],
            "b_normalized": br["normalized_name"]
        })

result = pd.DataFrame(missed)

print("\n========== MISSED MATCHES ==========")
print("Total known matches:", len(known))
print("Exact blocking misses:", len(result))

print("\nFirst 20 missed matches:")
print(result.head(20).to_string(index=False))

result.to_csv("missed_matches.csv", index=False)

print("\nSaved: missed_matches.csv")