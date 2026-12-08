import pandas as pd

files = {
    "Register A": "register_a.csv",
    "Register B": "register_b.csv"
}

for file_name, file_path in files.items():

    df = pd.read_csv(file_path)

    print(f"\n{'=' * 40}")
    print(file_name)
    print(f"{'=' * 40}")

    for column in df.columns:

        missing = df[column].isna().sum()

        missing_percentage = (missing / len(df)) * 100

        unique = df[column].nunique()

        print(
            f"{column}: "
            f"Missing={missing_percentage:.2f}%, "
            f"Unique={unique}"
        )