import json
import math

# Load original claims
with open("data/claims.json", "r", encoding="utf-8") as f:
    claims = json.load(f)

# Load generated answers
with open("outputs/answers.json", "r", encoding="utf-8") as f:
    answers = json.load(f)

# Load score check
with open("outputs/claims_check.json", "r", encoding="utf-8") as f:
    check = json.load(f)

print("\n========== FINAL VALIDATION ==========")

# 1. Check claim count
print("Original claims:", len(claims))
print("Generated answers:", len(answers))

assert len(claims) == 30
assert len(answers) == 30

# 2. Check IDs
claim_ids = [c["claim_id"] for c in claims]
answer_ids = [a["claim_id"] for a in answers]

assert len(set(answer_ids)) == 30
assert set(claim_ids) == set(answer_ids)

print("Claim IDs: PASS")

# 3. Check verdicts and required fields
valid_verdicts = {"supported", "contradicted", "unverifiable"}

for answer in answers:
    assert answer["verdict"] in valid_verdicts
    assert 0.34 <= float(answer["confidence"]) <= 1.0
    assert answer["primary_source"].strip()
    assert answer["reasoning"].strip()

print("Verdicts: PASS")
print("Confidence scores: PASS")
print("Sources and reasoning: PASS")

# 4. Recalculate expected scores
expected_correct = sum(float(a["confidence"]) for a in answers)

brier_scores = []

for answer in answers:
    c = float(answer["confidence"])
    brier = 1 - (c**2 + 2 * ((1-c)/2)**2)
    brier_scores.append(brier)

expected_brier = sum(brier_scores) / len(brier_scores)

assert math.isclose(
    float(check["expected_correct"]),
    expected_correct,
    abs_tol=0.0001
)

assert math.isclose(
    float(check["expected_brier"]),
    expected_brier,
    abs_tol=0.000001
)

print("Score calculations: PASS")

print("\n========== ALL CHECKS PASSED ==========")
print("Expected correct:", round(expected_correct, 4))
print("Expected Brier:", round(expected_brier, 6))