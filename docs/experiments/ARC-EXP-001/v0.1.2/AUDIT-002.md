# ARC-EXP-001 AUDIT-002 Report

## Scope

AUDIT-002 finalizes the v0.1.2-dev Intelligence Core after AUDIT-001. The pre-AUDIT-002 Evidence snapshot remains in [baseline/v0.1.2-dev](../../baseline/v0.1.2-dev/actual_exp001_evidence.before-audit.json).

## Corrections

### Decision Trace

- AND, OR, NOT and IF now preserve aggregate and child rule states.
- passed_conditions contains only leaf conditions with TRUE state.
- failed_conditions contains explicit FALSE violations.
- UNKNOWN remains separate.
- Recommended-rule FALSE or UNKNOWN produces CONDITIONAL.
- BlockingRules are treated as active only when their three-valued rule state is TRUE.

### Evidence Identity

- Evidence creation requires explicit Evidence Type and target column IDs.
- Dataset ID, source SHA-256, dataset version, attribute profile version and target column IDs are validated.
- The matcher rejects missing target IDs rather than bypassing the identity check.
- Discovery and matching receive the same dataset/context identity fields.

### Evidence Matching Rules

- Matching rules were moved from Python constants to [knowledge/evidence_matching_rules.json](../../../../knowledge/evidence_matching_rules.json).
- The existing seven scoped methods remain: D06, D07, V06, S14, S15, Q02 and D08 is not registered.
- D08 requires process mapping/documentation Evidence and is not connected to numerical AI4I Evidence in this implementation.

### UI Evidence

- Univariate, relationship and group analysis now create Evidence.
- Mechanical power, temperature difference and shaft frequency now create derived-Feature Evidence.
- Calculated derivatives remain calculated candidates, not verified fault evidence.
- Evidence is marked stale when Working data or Attribute Profile versions change.

## AI4I Evidence Matching

| Method | Evidence Match Count |
|---|---:|
| D06 | 2 |
| D07 | 2 |
| V06 | 0 |
| S14 | 0 |
| S15 | 0 |
| Q02 | 0 |
| D08 | 0 |

Matched methods: 2; NO_MATCH methods: 178.

## Verification

The independent verifier covers:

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

Source SHA-256 is separately verified. Absolute and relative tolerance are 1e-6.

## Test Results

- Python suite: 147 tests PASS
- JS Registry/engine self-tests: PASS
- Independent AI4I numeric verification: 10 metrics PASS
- Missing Evidence SHA-256: expected exit code 2
- Evidence matching: D06=2, D07=2, V06=0, S14=0, S15=0, Q02=0, D08=0

## Remaining Limitations

- Blind Track synthetic reruns verify routing invariance; full approved Working Dataset reruns need continued validation.
- D08 process mapping Evidence was not inferred from AI4I numerical data.
- Precision/recall and LLM comparison remain unmeasured.
- Physical fault hypotheses remain unverified.
