# Input Assumptions

## Input
- Primary input: input/practice-data.csv
- Expected records: 24
- Expected fields: 5
- Input is synthetic and fictional.
- Original input must remain unchanged.

## Fields
- run_id: Unique text identifier.
- stage: received, processing, shipped, complete.
- status: open, pending, closed.
- duration_seconds: Non-negative integer in seconds.
- version: Version 1 to Version 5.

## Validation Rules
1. All five fields are required.
2. Missing values must not be silently replaced.
3. run_id must be unique and follow RUN-0000 format.
4. Duration must be a non-negative integer.
5. Stage, status and version must match allowed values.
6. Invalid input must not produce a release output.

## Output
- Validated data retains the original five fields.
- No values are modified.
- Validation results are recorded separately.

## Limitations
- Local simulated workflow only.
- No production systems or real accounts.
- Local Git hooks provide a practice release gate,
  not server-enforced access control.