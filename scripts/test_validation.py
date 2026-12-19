import csv
import io
from pathlib import Path

from validate import validate, read_input, ROOT

rows = read_input(ROOT / "input" / "practice-data.csv")

missing = [rows[0].copy()]
missing[0]["status"] = ""

invalid = [rows[0].copy()]
invalid[0]["duration_seconds"] = "-5"

cases = [
    ("T01", "Normal input", rows,
     "Accept", True),

    ("T02", "Missing status", missing,
     "Reject", False),

    ("T03", "Negative duration", invalid,
     "Reject", False),
]

results = []

for test_id, name, data, expected, should_accept in cases:
    errors = validate(data)
    accepted = not errors

    observed = "Accept" if accepted else "Reject"
    passed = accepted == should_accept

    evidence = (
        f"{len(data)} records validated"
        if accepted else "; ".join(errors)
    )

    result = {
        "test_id": test_id,
        "test_case": name,
        "expected": expected,
        "observed": observed,
        "pass_fail": "PASS" if passed else "FAIL",
        "evidence": evidence
    }

    results.append(result)

    print(
        f"{test_id}: {result['pass_fail']} | "
        f"Expected: {expected} | Observed: {observed}"
    )

output = ROOT / "output" / "validation-results.csv"
output.parent.mkdir(exist_ok=True)

with open(output, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

print(f"Evidence saved: {output}")

if any(r["pass_fail"] == "FAIL" for r in results):
    raise SystemExit(1)

print("ALL TESTS PASSED")