import pandas as pd
import json
import os

# File paths
inventory_path = "research/claim_inventory.csv"
output_folder = "outputs"

os.makedirs(output_folder, exist_ok=True)

# Read inventory
df = pd.read_csv(inventory_path, dtype=str, keep_default_na=False)

# Check required fields
required_columns = [
    "claim_id",
    "verdict",
    "confidence",
    "primary_source",
    "reasoning"
]

for column in required_columns:
    if column not in df.columns:
        raise ValueError(f"Missing column: {column}")

# Validate data
if len(df) != 30:
    raise ValueError("Expected exactly 30 claims")

if df["claim_id"].nunique() != 30:
    raise ValueError("Duplicate claim IDs found")

if (df[required_columns] == "").any().any():
    raise ValueError("Some required fields are empty")

valid_verdicts = {"supported", "contradicted", "unverifiable"}

if not set(df["verdict"]).issubset(valid_verdicts):
    raise ValueError("Invalid verdict found")

# Convert inventory into answers
answers = []

for _, row in df.iterrows():
    answers.append({
        "claim_id": row["claim_id"],
        "verdict": row["verdict"],
        "confidence": float(row["confidence"]),
        "primary_source": row["primary_source"],
        "reasoning": row["reasoning"]
    })

# Save answers.json
answers_path = os.path.join(output_folder, "answers.json")

with open(answers_path, "w", encoding="utf-8") as file:
    json.dump(answers, file, indent=2, ensure_ascii=False)

print("answers.json generated successfully!")
print("Total answers:", len(answers))