# AI4I Reference Analysis

## Provenance

- Data source: local AI4I 2020 CSV supplied to the existing validation environment
- Row count: 10,000
- Column count: 14
- Missing cells: 0
- Duplicate rows: 0
- SHA-256: `dc6630cd9b1f0f853922fad78a1b6436570d3f1ec863f1dd5c4340ac56bc8a8e`
- Analysis date: 2026-11-29

This document is an independent numerical reference. ARC audit results, labels, or routing recommendations are not used as expected values.

## Label Distribution

| Column | 0 | 1 |
|---|---:|---:|
| Machine failure | 9661 | 339 |
| TWF | 9954 | 46 |
| HDF | 9885 | 115 |
| PWF | 9905 | 95 |
| OSF | 9902 | 98 |
| RNF | 9981 | 19 |

The target and auxiliary label relationship is not assumed to be semantically equivalent. Their values require label trust and observation-time verification before label-assisted analysis.

## Numeric Reference

| Variable | Mean | Median | Std | Q1 | Q3 | Min | Max | Skewness | Excess Kurtosis |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Air temperature [K] | 300.004930 | 300.100000 | 2.000259 | 298.300000 | 301.500000 | 295.300000 | 304.500000 | 0.114274 | -0.835962 |
| Process temperature [K] | 310.005560 | 310.100000 | 1.483734 | 308.800000 | 311.100000 | 305.700000 | 313.800000 | 0.015027 | -0.499734 |
| Rotational speed [rpm] | 1538.776100 | 1503.000000 | 179.284096 | 1423.000000 | 1612.000000 | 1168.000000 | 2886.000000 | 1.993171 | 7.392944 |
| Torque [Nm] | 39.986910 | 40.100000 | 9.968933 | 33.200000 | 46.800000 | 3.800000 | 76.600000 | -0.009517 | -0.013241 |
| Tool wear [min] | 107.951000 | 108.000000 | 63.654147 | 53.000000 | 162.000000 | 0.000000 | 253.000000 | 0.027292 | -1.166737 |

The Tool wear median column is repeated in the table for verification and is not evidence of a physical threshold.

## Major Physical Relationships

| Pair | Pearson | Spearman |
|---|---:|---:|
| Air temperature / Process temperature | 0.876107 | 0.864217 |
| Rotational speed / Torque | -0.875027 | -0.916474 |

These correlations are observational and do not establish causality. Row independence and measurement timing remain to be confirmed.

## Observations

- The relationship between air and process temperature is strong and should be investigated as an associated physical-variable relationship, not as automatic causality.
- Rotational speed and torque are strongly negatively related. Mechanical power `P = Tω` is a valid candidate derived feature because torque and speed units can be checked through confirmed attributes.
- Tool wear and product group require separate candidate analysis; no defect threshold is inferred.
- No Timestamp column or raw waveform is established. Time-based FFT, PSD, bearing diagnosis, envelope analysis, and order tracking remain blocked until acquisition evidence exists.
- Cp/Cpk requires specification limits and is not inferred from the observed distribution.

## Limits

- The data is synthetic production-style data.
- Label-assisted and blind tracks must be evaluated separately.
- No analysis result here establishes a fault mechanism.
- KPIs for lead time and recommendation quality are not measured until independent expected paths and user time records are available.

## Direct ARC Execution — 2026-11-29

The supplied AI4I CSV was registered through `register_csv` and audited through `ensure_audit` with the original 522048-byte file.

| Result | ARC value |
|---|---:|
| Source SHA-256 | `dc6630cd9b1f0f853922fad78a1b6436570d3f1ec863f1dd5c4340ac56bc8a8e` |
| Rows / columns | 10000 / 14 |
| Missing / duplicate rows | 0 / 0 |
| Dataset role | Mixed |
| Target label | 9661 normal / 339 failure |
| Auxiliary label 1s | TWF 46, HDF 115, PWF 95, OSF 98, RNF 19 |
| Target-vs-auxiliary OR mismatch | 27 rows |

### Label-assisted Track A

- The target and auxiliary label meanings were marked as user-confirmed for this track.
- The profile retained identifier, target, and auxiliary columns outside the general Feature set.
- Failure rows had lower mean rotational speed (1496.49 rpm versus 1540.26 rpm), higher mean torque (50.17 Nm versus 39.63 Nm), and higher mean tool wear (143.78 min versus 106.69 min).
- These differences are descriptive and do not establish a failure mechanism or a threshold.

### Blind Track B

- The target and all auxiliary labels were excluded from the Feature set.
- Blind Feature candidates remained Type, air temperature, process temperature, rotational speed, torque, and tool wear.
- Identifiers and label columns remained excluded.
- The blind track did not use public AI4I fault-generation rules.

### Physical and routing conclusion

- Rotational speed and torque were strongly negatively associated (Pearson -0.875027, Spearman -0.916474).
- Air and process temperature were strongly positively associated (Pearson 0.876107, Spearman 0.864217).
- Mechanical power was calculated for all 10,000 rows as `P = 2πNT/60`; mean 6279.745 W and median 6271.027 W.
- Process-minus-air temperature difference had mean 10.001 K.
- Shaft frequency had mean 25.646 Hz.
- D06 descriptive statistics was CONDITIONAL because missing-data inspection was not explicitly confirmed.
- D07 operating-regime and V06/S14 frequency routes were blocked or unknown because a real Timestamp, raw waveform, sensor sampling, segment, and acquisition bandwidth were not established.
- D07, V06, and S14 were not converted into defect diagnoses.

### Final conclusion

ARC successfully completed the direct CSV input, Audit, Attribute, EDA, Physical Feature, Evidence, and Routing pipeline for AI4I.

The strongest supported result is that numerical process relationships and label-associated distributions differ, especially rotational speed/torque and the normal/failure groups. Mechanical power and temperature difference are valid calculated candidates, but not validated fault evidence.

Track A and Track B were separated and 27 target-vs-auxiliary OR mismatches were preserved. No label inconsistency was automatically corrected.

FFT, PSD, bearing frequencies, envelope analysis, order tracking, Cp/Cpk, and actual fault-cause conclusions remain blocked or unverified because required physical evidence is absent. Recommendation precision, recall, KPI, and field generalization were not measured.

## D06 / D07 Correction and Artifact Verification

- Missing inspection was promoted to `missing_checked=YES` only because every audited column has a directly computed missing count. Missing 0 is a computed fact, while label trust and semantic meanings remain separately confirmed states.
- D06 is now `RECOMMENDED` for AI4I because numeric data and completed missing inspection satisfy both required and recommended audit conditions.
- D07 remains distinct from Timestamp-only change-point methods. The D07 temporal branch still requires `time_series=YES`; for a confirmed tabular dataset the static operating-regime/cluster route may be recommended or conditional without claiming time transitions.
- In the actual AI4I trace D07 is `CONDITIONAL` because control and segment information is unknown. It is not blocked solely by the absence of Timestamp.
- V06, S14, and S15 remain blocked or unknown where time series, waveform, sampling, or acquisition evidence is absent.
- The blind track passes column-scope review: target and auxiliary labels and identifiers are outside `feature_columns`; public AI4I fault-generation rules are not used by blind routing.

Actual Evidence and Decision Trace JSON: [actual_exp001_evidence.json](actual_exp001_evidence.json).
