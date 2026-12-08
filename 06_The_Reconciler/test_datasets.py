
import pandas as pd
from src.normalize import normalize

# ==========================================
# STEP 1: LOAD DATASETS
# ==========================================

df_a = pd.read_csv("register_a.csv")
df_b = pd.read_csv("register_b.csv")

# ==========================================
# STEP 2: NORMALIZE COMPANY NAMES
# ==========================================

df_a["normalized_name"] = df_a["name"].apply(normalize)
df_b["normalized_name"] = df_b["name"].apply(normalize)

# ==========================================
# STEP 3: DISPLAY ORIGINAL AND NORMALIZED NAMES
# ==========================================

print("\n========== REGISTER A ==========")

print(
    df_a[["name", "normalized_name"]]
    .head(15)
    .to_string(index=False)
)

print("\n========== REGISTER B ==========")

print(
    df_b[["name", "normalized_name"]]
    .head(15)
    .to_string(index=False)
)

# ==========================================
# STEP 4: DATASET STATISTICS
# ==========================================

print("\n========== DATASET STATISTICS ==========")

print("Register A records:", len(df_a))
print("Register B records:", len(df_b))

print(
    "Empty normalized names in A:",
    (df_a["normalized_name"] == "").sum()
)

print(
    "Empty normalized names in B:",
    (df_b["normalized_name"] == "").sum()
)

print(
    "Unique normalized names in A:",
    df_a["normalized_name"].nunique()
)

print(
    "Unique normalized names in B:",
    df_b["normalized_name"].nunique()
)

# ==========================================
# STEP 5: DUPLICATE ANALYSIS
# ==========================================

# Exclude empty normalized names
valid_a = df_a[df_a["normalized_name"] != ""].copy()
valid_b = df_b[df_b["normalized_name"] != ""].copy()

# Count occurrences of each normalized name
duplicates_a = valid_a["normalized_name"].value_counts()
duplicates_b = valid_b["normalized_name"].value_counts()

print("\n========== DUPLICATE ANALYSIS ==========")

print(
    "Duplicate rows in A (excluding empty names):",
    valid_a["normalized_name"].duplicated().sum()
)

print(
    "Duplicate rows in B (excluding empty names):",
    valid_b["normalized_name"].duplicated().sum()
)

# ==========================================
# STEP 6: DISPLAY TOP DUPLICATE NAMES
# ==========================================

print("\n========== TOP DUPLICATE NAMES IN A ==========")

print(
    duplicates_a[duplicates_a > 1]
    .head(15)
    .to_string()
)

print("\n========== TOP DUPLICATE NAMES IN B ==========")

print(
    duplicates_b[duplicates_b > 1]
    .head(15)
    .to_string()
)

# ==========================================
# STEP 7: INSPECT ORIGINAL RECORDS
# ==========================================

print("\n========== ORIGINAL RECORDS FOR DUPLICATES IN A ==========")

# Select five duplicate company names
duplicate_names = duplicates_a[duplicates_a > 1].head(5).index

for name in duplicate_names:

    print("\nCompany:", name)

    matching_records = valid_a[
        valid_a["normalized_name"] == name
    ]

    print(
        matching_records[
            [
                "record_id",
                "name",
                "jurisdiction",
                "city",
                "address_line",
                "incorporated"
            ]
        ].to_string(index=False)
    )

print("\n========== DATASET INSPECTION COMPLETED ==========")
