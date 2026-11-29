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
