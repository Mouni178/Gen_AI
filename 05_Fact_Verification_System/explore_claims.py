import json

# Step 1: Load the dataset
with open("data/claims.json", "r", encoding="utf-8") as file:
    claims = json.load(file)

# Step 2: Count the claims
print("Total claims:", len(claims))

# Step 3: Display claim IDs and statements
for claim in claims:
    print("\nClaim ID:", claim["claim_id"])
    print("Claim:", claim["claim"])
    print("Source:", claim["stated_source"])
    print("As of:", claim["as_of"])