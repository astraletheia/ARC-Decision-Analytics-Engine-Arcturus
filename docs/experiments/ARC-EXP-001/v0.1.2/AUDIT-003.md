# ARC-EXP-001 AUDIT-003 Report

## Scope

AUDIT-003 finalizes the two P0 hotfix areas reported after AUDIT-002:

- Final method status is computed from aggregate rule states.
- Evidence target column IDs are checked for every Analysis Track.

## Decision Correction

- Required aggregate FALSE returns BLOCKED.
- Required aggregate UNKNOWN returns UNKNOWN.
- Required aggregate TRUE satisfies the rule group.
- Recommended aggregate FALSE or UNKNOWN produces a CONDITIONAL candidate.
- Blocking aggregate TRUE activates the block.
- Blocking aggregate FALSE leaves the block inactive.
- Blocking aggregate UNKNOWN keeps the result UNKNOWN.
- Leaf states remain available in `rule_traces`; they are not used alone to override the aggregate status.

Tests include TRUE/FALSE and TRUE/UNKNOWN OR cases, AND and NOT cases, IF branch selection, and compound blocking rules.

## Evidence Identity Correction

- All tracks now require a non-empty target column ID set.
- Target IDs must be a subset of the Discovery/Matching context target IDs.
- Dataset ID, Source SHA-256, Dataset Version and Attribute Profile Version remain mandatory.
- `both` is no longer an exception from target ID validation.

## Blind Test Scope

The current negative test changes synthetic label values and confirms that Blind Context excludes label evidence and label conditions. Full approved Working Dataset reruns across the complete pipeline remain a v0.1.3 scope item.

## Verification

The final AI4I verifier covers 10 independent metrics with absolute and relative tolerances of 1e-6. Source SHA-256 is independently checked. Missing or mismatched evidence identity remains a verification failure.

## Test Results

- Python suite: 151 tests PASS
- JS Registry/engine self-tests: PASS
- Independent AI4I numeric verification: 10 metrics PASS
- D06 Evidence matches: 2
- D07 Evidence matches: 2
- V06, S14 and D08 Evidence matches: 0
- Full approved Working Dataset Blind rerun: v0.1.3 scope
