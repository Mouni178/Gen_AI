from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

print("========== CANDIDATE FILE INSPECTION ==========")

files = list(BASE_DIR.rglob("*candidate*.csv"))

if not files:
    print("No candidate CSV files found.")
else:
    for file in files:
        print("\nFile:", file)

        df = pd.read_csv(file, nrows=5)

        print("Columns:", df.columns.tolist())
        print("Sample:")
        print(df.head())

print("\n========== COMPLETED ==========")