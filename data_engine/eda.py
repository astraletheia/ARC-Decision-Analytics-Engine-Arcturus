import numpy as np
import pandas as pd


def univariate(frame, columns=None):
    frame = frame.copy(deep=False)
    selected = list(columns or frame.columns)
    result = {"status": "computed", "variables": {}}
    for column in selected:
        if column not in frame:
            raise ValueError("존재하지 않는 분석 컬럼입니다.")
        series = frame[column]
        if pd.api.types.is_numeric_dtype(series):
            numeric = pd.to_numeric(series, errors="coerce").replace([np.inf, -np.inf], np.nan).dropna()
            if numeric.empty:
                result["variables"][column] = {"kind": "numeric", "status": "unknown", "count": 0}
                continue
            values = numeric.to_numpy(dtype=float)
            q1, q3 = np.quantile(values, [0.25, 0.75])
            iqr = q3 - q1
            counts, edges = np.histogram(values, bins=min(30, len(values)))
            result["variables"][column] = {
                "kind": "numeric",
                "status": "computed",
                "count": int(len(values)),
                "mean": float(np.mean(values)),
                "median": float(np.median(values)),
                "std_sample": float(np.std(values, ddof=1)) if len(values) > 1 else None,
                "variance_sample": float(np.var(values, ddof=1)) if len(values) > 1 else None,
                "std_population": float(np.std(values)),
                "variance_population": float(np.var(values)),
                "min": float(np.min(values)),
                "max": float(np.max(values)),
                "q1": float(q1),
                "q3": float(q3),
                "iqr": float(iqr),
                "skewness": float(numeric.skew()) if len(values) > 2 else None,
                "kurtosis_excess": float(numeric.kurt()) if len(values) > 3 else None,
                "extreme_iqr_candidates": int(np.count_nonzero((values < q1 - 1.5 * iqr) | (values > q3 + 1.5 * iqr))),
                "histogram": {"counts": counts.tolist(), "edges": edges.tolist()},
            }
        else:
            counts = series.astype("string").value_counts(dropna=True)
            result["variables"][column] = {
                "kind": "categorical",
                "status": "computed",
                "count": int(series.notna().sum()),
                "missing": int(series.isna().sum()),
                "frequencies": {str(key): int(value) for key, value in counts.items()},
            }
    return result


def relationship_analysis(frame, columns=None):
    selected = list(columns or frame.select_dtypes(include="number").columns)
    if any(column not in frame for column in selected):
        raise ValueError("존재하지 않는 관계 분석 컬럼입니다.")
    numeric = frame[selected].apply(pd.to_numeric, errors="coerce")
    numeric = numeric.replace([np.inf, -np.inf], np.nan)
    pairs = {}
    for left in selected:
        for right in selected:
            if left == right:
                continue
            key = tuple(sorted((left, right)))
            if key in pairs:
                continue
            valid = numeric[[left, right]].dropna()
            pearson = valid[left].corr(valid[right], method="pearson") if len(valid) >= 2 else None
            if len(valid) >= 2:
                left_rank = valid[left].rank(method="average")
                right_rank = valid[right].rank(method="average")
                spearman = left_rank.corr(right_rank, method="pearson")
            else:
                spearman = None
            pairs[key] = {
                "left": key[0],
                "right": key[1],
                "valid_count": int(len(valid)),
                "pearson": None if pd.isna(pearson) else float(pearson),
                "spearman": None if pd.isna(spearman) else float(spearman),
            }
    return {
        "status": "computed",
        "method": "pairwise-complete Pearson and Spearman correlation",
        "limitations": "상관계수는 인과관계를 의미하지 않으며 관측 독립성 및 의존성을 별도로 확인해야 합니다.",
        "pairs": list(pairs.values()),
    }


def group_statistics(frame, numeric_column, group_column):
    if numeric_column not in frame or group_column not in frame:
        raise ValueError("존재하지 않는 그룹 분석 컬럼입니다.")
    numeric = pd.to_numeric(frame[numeric_column], errors="coerce").replace([np.inf, -np.inf], np.nan)
    groups = {}
    for group, index in frame.groupby(group_column, dropna=False).groups.items():
        values = numeric.loc[index].dropna().to_numpy(dtype=float)
        if not len(values):
            continue
        q1, q3 = np.quantile(values, [0.25, 0.75])
        groups[str(group)] = {
            "count": int(len(values)),
            "mean": float(np.mean(values)),
            "median": float(np.median(values)),
            "std_sample": float(np.std(values, ddof=1)) if len(values) > 1 else None,
            "variance_sample": float(np.var(values, ddof=1)) if len(values) > 1 else None,
            "q1": float(q1),
            "q3": float(q3),
            "iqr": float(q3 - q1),
            "min": float(np.min(values)),
            "max": float(np.max(values)),
        }
    return {
        "status": "computed",
        "numeric_column": numeric_column,
        "group_column": group_column,
        "groups": groups,
        "limitations": "기술통계 비교이며 반복 관측 독립성이 확인되지 않으면 추론 검정을 실행하지 않습니다.",
    }
