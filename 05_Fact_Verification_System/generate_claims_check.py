import json

# Read answers.json
with open("outputs/answers.json", "r", encoding="utf-8") as file:
    answers = json.load(file)

# Calculate expected correct
expected_correct = sum(
    answer["confidence"] for answer in answers
)

# Calculate expected Brier score
brier_scores = []

for answer in answers:
    c = answer["confidence"]

    brier = 1 - (
        c**2 + 2 * ((1 - c) / 2)**2
    )

    brier_scores.append(brier)

expected_brier = sum(brier_scores) / len(brier_scores)

# Create claims_check
claims_check = {
    "expected_correct": round(expected_correct, 4),
    "expected_brier": round(expected_brier, 6),
    "how_you_measured": (
        "Expected correct is the sum of the selected-verdict confidence "
        "scores across all claims. Expected Brier score is the mean of "
        "the per-claim multiclass Brier scores, calculated using "
        "1 - (c^2 + 2*((1-c)/2)^2), where c is the confidence "
        "assigned to the selected verdict."
    )
}

# Save JSON
with open("outputs/claims_check.json", "w", encoding="utf-8") as file:
    json.dump(claims_check, file, indent=2)

print("claims_check.json generated successfully!")
print(json.dumps(claims_check, indent=2))