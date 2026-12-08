import pandas as pd


FEATURE_FILE = "known_match_features.csv"


def inspect_training_data():

    df = pd.read_csv(FEATURE_FILE)

    print("\n========== MATCHER DATA INSPECTION ==========")

    print("Available rows:", len(df))

    print("\nFeature columns:")

    feature_columns = [
        "name_ratio",
        "token_sort",
        "token_set",
        "jurisdiction_agreement",
        "city_similarity",
        "address_similarity",
        "incorporation_year_agreement"
    ]

    for column in feature_columns:
        print(column, ":", df[column].describe().round(2).to_dict())

    print(
        "\nThese rows are known positive matches. "
        "A reliable negative training set is still required."
    )

    print(
        "Do not train a binary classifier until the meaning "
        "of missing B labels has been confirmed."
    )


if __name__ == "__main__":
    inspect_training_data()