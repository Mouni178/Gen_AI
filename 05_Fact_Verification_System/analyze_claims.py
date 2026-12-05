import json
from collections import Counter

# Load dataset
with open("data/claims.json", "r", encoding="utf-8") as file:
    claims = json.load(file)

# Extract stated sources
sources = [claim["stated_source"] for claim in claims]

# Count source occurrences
source_counts = Counter(sources)

print("========== SOURCE ANALYSIS ==========")

for source, count in source_counts.items():
    print(f"{source}: {count}")

print("\nTotal unique stated sources:", len(source_counts))