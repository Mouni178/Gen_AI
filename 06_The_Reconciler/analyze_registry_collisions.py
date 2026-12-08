import pandas as pd
import re

def normalize_reference(value):
    if pd.isna(value):
        return None
    value = str(value).strip().upper()
    value = re.sub(r"^[AB](?=\d+$)", "", value)
    return value if value else None

def main():
    a = pd.read_csv("register_a.csv", dtype={"registry_ref": "string"})
    b = pd.read_csv("register_b.csv", dtype={"registry_ref": "string"})

    a["normalized_ref"] = a["registry_ref"].apply(normalize_reference)
    b["normalized_ref"] = b["registry_ref"].apply(normalize_reference)

    a_valid = a.dropna(subset=["normalized_ref"])
    b_valid = b.dropna(subset=["normalized_ref"])

    a_counts = a_valid.groupby("normalized_ref").size().rename("A_count")
    b_counts = b_valid.groupby("normalized_ref").size().rename("B_count")

    collisions = pd.concat([a_counts, b_counts], axis=1, join="inner").dropna()

    collisions["candidate_count"] = (
        collisions["A_count"] * collisions["B_count"]
    )

    print("\n========== NEW REGISTRY COLLISION ANALYSIS ==========")
    print("Unique shared references:", len(collisions))
    print("References with multiple A records:", (collisions["A_count"] > 1).sum())
    print("References with multiple B records:", (collisions["B_count"] > 1).sum())
    print("References producing multiple candidates:", (collisions["candidate_count"] > 1).sum())
    print("Total registry candidate pairs:", collisions["candidate_count"].sum())

    print("\n========== DIRECT VERIFICATION ==========")

    for ref in ["47061543", "12931526", "31542213"]:
        ac = (a_valid["normalized_ref"] == ref).sum()
        bc = (b_valid["normalized_ref"] == ref).sum()

        print(f"\nReference: {ref}")
        print("A records:", ac)
        print("B records:", bc)
        print("Expected candidate pairs:", ac * bc)

    print("\n========== COMPLETED ==========")

if __name__ == "__main__":
    main()
