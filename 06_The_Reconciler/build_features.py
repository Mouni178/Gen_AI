import pandas as pd
from rapidfuzz import fuzz
from src.normalize import normalize


def clean(value):
    if pd.isna(value):
        return ""
    return normalize(str(value))


def similarity(x, y):
    if not x or not y:
        return None
    return fuzz.ratio(x, y)


def date_year(value):
    if pd.isna(value) or not str(value).strip():
        return None

    parsed = pd.to_datetime(value, errors="coerce")

    if pd.isna(parsed):
        return None

    return parsed.year


def build_features(a, b):

    name_a = clean(a["name"])
    name_b = clean(b["name"])

    city_a = clean(a["city"])
    city_b = clean(b["city"])

    address_a = clean(a["address_line"])
    address_b = clean(b["address_line"])

    jurisdiction_a = clean(a["jurisdiction"])
    jurisdiction_b = clean(b["jurisdiction"])

    year_a = date_year(a["incorporated"])
    year_b = date_year(b["incorporated"])

    return {
        "name_ratio": fuzz.ratio(name_a, name_b),
        "token_sort": fuzz.token_sort_ratio(name_a, name_b),
        "token_set": fuzz.token_set_ratio(name_a, name_b),

        "jurisdiction_agreement": (
            int(jurisdiction_a == jurisdiction_b)
            if jurisdiction_a and jurisdiction_b else -1
        ),

        "city_similarity": (
            similarity(city_a, city_b)
            if city_a and city_b else -1
        ),

        "address_similarity": (
            similarity(address_a, address_b)
            if address_a and address_b else -1
        ),

        "incorporation_year_agreement": (
            int(year_a == year_b)
            if year_a is not None and year_b is not None else -1
        )
    }


if __name__ == "__main__":

    a_df = pd.read_csv("register_a.csv")
    b_df = pd.read_csv("register_b.csv")

    a_lookup = a_df.set_index("record_id")
    b_lookup = b_df.set_index("record_id")

    sample = pd.read_csv("sample_key.csv")
    known = sample.dropna(subset=["b_record_id"])

    output = []

    for row in known.itertuples():

        if row.a_record_id not in a_lookup.index:
            continue

        if row.b_record_id not in b_lookup.index:
            continue

        ar = a_lookup.loc[row.a_record_id]
        br = b_lookup.loc[row.b_record_id]

        features = build_features(ar, br)

        features["a_record_id"] = row.a_record_id
        features["b_record_id"] = row.b_record_id

        output.append(features)

    result = pd.DataFrame(output)

    result.to_csv("known_match_features.csv", index=False)

    print("Feature extraction completed.")
    print("Pairs evaluated:", len(result))
    print("Saved: known_match_features.csv")