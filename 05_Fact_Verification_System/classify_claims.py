import json

# Step 1: Load the dataset
with open("data/claims.json", "r", encoding="utf-8") as file:
    claims = json.load(file)


# Step 2: Define classification function
def classify_claim(claim_text):

    text = claim_text.lower()

    # Legal provisions
    if any(word in text for word in [
        "article", "provides that", "specifies that"
    ]):
        return "Legal Provisions"

    # Private information
    elif any(word in text for word in [
        "confidential", "privately", "closed-door",
        "internal", "anonymity"
    ]):
        return "Private Information"

    # Administrative information
    elif any(word in text for word in [
        "number of staff", "liquidity measures",
        "budget documentation"
    ]):
        return "Administrative Information"

    # Negotiation procedures
    elif any(word in text for word in [
        "drafting committee", "draft text",
        "formal tabling", "review conference"
    ]):
        return "Negotiation Procedures"

    # Treaty withdrawal
    elif any(word in text for word in [
        "withdrawal", "withdrawn"
    ]):
        return "Treaty Withdrawal"

    # Organisation membership
    elif any(word in text for word in [
        "wto", "nato", "member country",
        "member of the"
    ]):
        return "Organisation Membership"

    # Treaty membership
    elif any(word in text for word in [
        "state party", "states parties",
        "became a party"
    ]):
        return "Treaty Membership"

    # Treaty events
    elif any(word in text for word in [
        "entered into force", "signed",
        "ratified", "deposited", "accession"
    ]):
        return "Treaty Events"

    else:
        return "Other"


# Step 3: Classify all claims
print("========== CLAIM CLASSIFICATION ==========")

for claim in claims:

    category = classify_claim(claim["claim"])

    print(f'{claim["claim_id"]} | {category}')


# Step 4: Count categories
print("\n========== CATEGORY SUMMARY ==========")

categories = {}

for claim in claims:

    category = classify_claim(claim["claim"])

    categories[category] = categories.get(category, 0) + 1


for category, count in categories.items():
    print(f"{category}: {count}")

print("\nTotal claims:", len(claims))