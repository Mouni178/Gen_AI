import pandas as pd
import re


def normalize_reference(value):
    if pd.isna(value):
        return None

    value = str(value).strip().upper()
    value = re.sub(r"^[AB](?=\d+$)", "", value)

    return value if value else None


def main():

    a = pd.read_csv(
        "register_a.csv",
        dtype={"registry_ref": "string"}
    )

    b = pd.read_csv(
        "register_b.csv",
        dtype={"registry_ref": "string"}
    )

    a["normalized_ref"] = a["registry_ref"].apply(
        normalize_reference
    )

    b["normalized_ref"] = b["registry_ref"].apply(
        normalize_reference
    )

    a_valid = a.dropna(subset=["normalized_ref"])
    b_valid = b.dropna(subset=["normalized_ref"])

    a_counts = (
        a_valid.groupby("normalized_ref")
        .size()
        .rename("A_count")
    )

    b_counts = (
        b_valid.groupby("normalized_ref")
        .size()
        .rename("B_count")
    )

    collisions = pd.concat(
        [a_counts, b_counts],
        axis=1,
        join="inner"
    ).dropna()

    collisions["A_count"] = collisions["A_count"].astype(int)
    collisions["B_count"] = collisions["B_count"].astype(int)

    collisions["candidate_count"] = (
        collisions["A_count"] * collisions["B_count"]
    )

    print("\n========== REGISTRY COLLISION ANALYSIS ==========")

    print("\nUnique shared references:", len(collisions))

    print(
        "References with multiple A records:",
        (collisions["A_count"] > 1).sum()
    )

    print(
        "References with multiple B records:",
        (collisions["B_count"] > 1).sum()
    )

    print(
        "References producing multiple candidates:",
        (collisions["candidate_count"] > 1).sum()
    )

    print(
        "Total registry candidate pairs:",
        collisions["candidate_count"].sum()
    )

    print("\nTop 15 collision references:\n")

    print(
        collisions[collisions["candidate_count"] > 1]
        .sort_values("candidate_count", ascending=False)
        .head(15)
        .to_string()
    )

    print("\n========== DIRECT VERIFICATION ==========")

    for ref in ["47061543", "12931526", "31542213"]:

        a_count = (
            a_valid["normalized_ref"] == ref
        ).sum()

        b_count = (
            b_valid["normalized_ref"] == ref
        ).sum()

        print(f"\nReference: {ref}")
        print("A records:", a_count)
        print("B records:", b_count)
        print("Expected candidate pairs:", a_count * b_count)

    print("\n========== COMPLETED ==========")


if __name__ == "__main__":
    main()