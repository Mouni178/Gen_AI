import pandas as pd


def evaluate_candidates(candidate_file="candidate_pairs.csv"):

    sample = pd.read_csv("sample_key.csv")
    candidates = pd.read_csv(candidate_file)

    known = sample.dropna(subset=["b_record_id"])

    known_pairs = set(
        zip(known["a_record_id"], known["b_record_id"])
    )

    candidate_pairs = set(
        zip(
            candidates["a_record_id"],
            candidates["b_record_id"]
        )
    )

    found = known_pairs & candidate_pairs
    missed = known_pairs - candidate_pairs

    recall = len(found) / len(known_pairs) if known_pairs else 0

    print("\n========== CANDIDATE EVALUATION ==========")
    print("Known positive pairs:", len(known_pairs))
    print("Candidate pairs:", len(candidate_pairs))
    print("Known matches found:", len(found))
    print("Known matches missed:", len(missed))
    print(f"Candidate recall: {recall:.2%}")


if __name__ == "__main__":
    evaluate_candidates()