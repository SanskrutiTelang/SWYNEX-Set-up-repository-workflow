import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

FIELDS = [
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version"
]

STAGES = {"received", "processing", "shipped", "complete"}
STATUSES = {"open", "pending", "closed"}
VERSIONS = {f"Version {i}" for i in range(1, 6)}


def validate(rows):
    errors = []
    seen = set()

    if not rows:
        return ["Input is empty"]

    for number, row in enumerate(rows, start=2):
        if any(not row.get(field) for field in FIELDS):
            errors.append(f"Row {number}: missing value")
            continue

        run_id = row["run_id"]

        if not re.fullmatch(r"RUN-\d{4}", run_id):
            errors.append(f"Row {number}: invalid run_id")

        if run_id in seen:
            errors.append(f"Row {number}: duplicate run_id")

        seen.add(run_id)

        if row["stage"] not in STAGES:
            errors.append(f"Row {number}: invalid stage")

        if row["status"] not in STATUSES:
            errors.append(f"Row {number}: invalid status")

        if row["version"] not in VERSIONS:
            errors.append(f"Row {number}: invalid version")

        if not re.fullmatch(r"\d+", row["duration_seconds"]):
            errors.append(f"Row {number}: invalid duration")

    return errors


def read_input(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)

        if reader.fieldnames != FIELDS:
            raise ValueError("Missing or incorrect CSV headers")

        rows = list(reader)

        if any(None in row for row in rows):
            raise ValueError("Unexpected extra CSV columns")

        return rows


def main():
    source = ROOT / "input" / "practice-data.csv"
    output = ROOT / "output" / "validated-data.csv"

    try:
        rows = read_input(source)
        errors = validate(rows)

        if errors:
            print("VALIDATION FAILED")
            for error in errors:
                print(error)
            return 1

        output.parent.mkdir(exist_ok=True)

        with open(output, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows)

        print(f"VALIDATION PASSED: {len(rows)} records")
        print(f"Output: {output}")
        return 0

    except (OSError, ValueError, csv.Error) as error:
        print(f"VALIDATION FAILED: {error}")
        return 1


if __name__ == "__main__":
    sys.exit(main())