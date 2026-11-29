# ARC-EXP-001 AUDIT-001 Report

## Scope

This report records corrections to the v0.1.2-dev Intelligence Core snapshot. The prior snapshot is preserved at [baseline/v0.1.2-dev](../../baseline/v0.1.2-dev/actual_exp001_evidence.before-audit.json).

## Corrected Results

- Evidence matching now uses explicit Evidence Types and confirmed physical quantity IDs.
- Undefined Evidence Types are not matched.
- Evidence identity requires Dataset ID, source SHA-256, dataset version, attribute profile version, target column IDs and compatible Analysis Track.
- Failed and stale Evidence are excluded.
- The Registry was not changed to add ad hoc blocking rules.
- The audit found no `blockingRules` or `blockedRules` entries in the existing 180-method Registry.
- Existing AND/OR semantics are aligned with the JavaScript engine's three-valued logic.
- Independent comparison now counts missing required metrics as hard failures.
- Missing Evidence SHA-256 and dataset identity no longer fall back to reference data.
- The generator uses Method Discovery output to build routing instead of a fixed Method ID list.
- Separate Label-assisted and Blind routing reports are generated.
- Mechanical power evidence is connected to the verified minimal engineering knowledge contract.

## AI4I Evidence Matching

| Method | Evidence Match Count |
|---|---:|
| D06 | 2 |
| D07 | 2 |
| V06 | 0 |
| S14 | 0 |
| S15 | 0 |
| Q02 | 0 |

Matched methods: 3. NO_MATCH methods: 177.

## Independent Verification

The following 10 metrics are compared:

1. Rotational speed mean
2. Rotational speed median
3. Torque mean
4. Air/process temperature Pearson
5. Air/process temperature Spearman
6. Rotational speed/torque Pearson
7. Rotational speed/torque Spearman
8. Mechanical power mean
9. Mechanical power median
10. Temperature difference mean

Source SHA-256 is verified separately. Absolute tolerance and relative tolerance are both 1e-6. Missing metrics and identity mismatches are failures.

## Test Commands

```powershell
python -m unittest discover -s tests -p "test_*.py"
node tests/engine.cjs
python tools/generate_exp001_artifacts.py
python tools/verify_exp001_reference.py --evidence docs/experiments/ARC-EXP-001/actual_exp001_evidence.json --fail-on-mismatch
```

## Remaining Limitations

- The complete 180-method Registry is discovered, but only methods with explicit Evidence rules receive Evidence matching.
- Some methods remain UNKNOWN/BLOCKED until real acquisition and semantic attributes exist.
- Blind label reordering was verified in a synthetic routing context; full approved working-data reruns remain to be expanded.
- Recommendation precision/recall remains unmeasured.
