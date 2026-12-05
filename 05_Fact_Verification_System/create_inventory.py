import json
import csv

# Load claims
with open("data/claims.json", "r", encoding="utf-8") as file:
    claims = json.load(file)


# Classify claims
def classify_claim(claim_text):

    text = claim_text.lower()

    if any(word in text for word in ["article", "provides that", "specifies that"]):
        return "Legal Provisions"

    elif any(word in text for word in ["confidential", "privately", "closed-door", "internal", "anonymity"]):
        return "Private Information"

    elif any(word in text for word in ["number of staff", "liquidity measures", "budget documentation"]):
        return "Administrative Information"

    elif any(word in text for word in ["drafting committee", "draft text", "formal tabling", "review conference"]):
        return "Negotiation Procedures"

    elif any(word in text for word in ["withdrawal", "withdrawn"]):
        return "Treaty Withdrawal"

    elif any(word in text for word in ["wto", "nato", "member country", "member of the"]):
        return "Organisation Membership"

    elif any(word in text for word in ["state party", "states parties", "became a party"]):
        return "Treaty Membership"

    elif any(word in text for word in ["entered into force", "signed", "ratified", "deposited", "accession"]):
        return "Treaty Events"

    else:
        return "Other"


# Create inventory
inventory = []

for claim in claims:

    category = classify_claim(claim["claim"])

    inventory.append({
        "claim_id": claim["claim_id"],
        "claim": claim["claim"],
        "stated_source": claim["stated_source"],
        "as_of": claim["as_of"],
        "category": category,
        "verification_status": "Not Started",
        "primary_source": "",
        "verdict": "",
        "confidence": ""
    })


# Write CSV file
with open("research/claim_inventory.csv", "w", newline="", encoding="utf-8") as file:

    fieldnames = inventory[0].keys()

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(inventory)


print("Claim inventory created successfully!")
print("Total claims:", len(inventory))