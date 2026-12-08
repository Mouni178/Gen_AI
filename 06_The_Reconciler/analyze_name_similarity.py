import pandas as pd
from rapidfuzz import fuzz
from src.normalize import normalize

a = pd.read_csv("register_a.csv")
b = pd.read_csv("register_b.csv")
sample = pd.read_csv("sample_key.csv")

a["normalized_name"] = a["name"].fillna("").apply(normalize)
b["normalized_name"] = b["name"].fillna("").apply(normalize)

known = sample.dropna(subset=["b_record_id"])

a_lookup = a.set_index("record_id")
b_lookup = b.set_index("record_id")

results = []

for row in known.itertuples():

    if row.a_record_id not in a_lookup.index:
        continue

    if row.b_record_id not in b_lookup.index:
        continue

    name_a = a_lookup.loc[row.a_record_id, "normalized_name"]
    name_b = b_lookup.loc[row.b_record_id, "normalized_name"]

    results.append({
        "a_id": row.a_record_id,
        "b_id": row.b_record_id,
        "name_a": name_a,
        "name_b": name_b,
        "ratio": fuzz.ratio(name_a, name_b),
        "token_sort": fuzz.token_sort_ratio(name_a, name_b),
        "token_set": fuzz.token_set_ratio(name_a, name_b)
    })

df = pd.DataFrame(results)

print("\n========== NAME SIMILARITY ==========")
print("Evaluated pairs:", len(df))

for column in ["ratio", "token_sort", "token_set"]:
    print(f"\n{column}")
    print(df[column].describe().round(2))

print("\nLowest 15 token-sort scores:")
print(
    df.nsmallest(15, "token_sort")[
        ["name_a", "name_b", "ratio", "token_sort", "token_set"]
    ].to_string(index=False)
)

df.to_csv("name_similarity_results.csv", index=False)

print("\nSaved: name_similarity_results.csv")