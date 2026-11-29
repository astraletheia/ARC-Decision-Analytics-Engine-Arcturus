import numpy as np
import pandas as pd


def effect_comparison(frame, numeric_column, group_column):
    """Descriptive two-group effect with a Welch test statistic, when assumptions are reviewable."""
    if numeric_column not in frame or group_column not in frame:
        raise ValueError("분석 컬럼 또는 그룹 컬럼이 없습니다.")
    numeric = pd.to_numeric(frame[numeric_column], errors="coerce").replace([np.inf, -np.inf], np.nan)
    groups = []
    for group, index in frame.groupby(group_column, dropna=False).groups.items():
        values = numeric.loc[index].dropna().to_numpy(dtype=float)
        if len(values):
            groups.append((str(group), values))
    if len(groups) != 2:
        raise ValueError("효과 크기 비교는 두 개의 유효 그룹이 필요합니다.")
    (name_a, a), (name_b, b) = groups
    mean_a, mean_b = float(np.mean(a)), float(np.mean(b))
    var_a, var_b = float(np.var(a, ddof=1)), float(np.var(b, ddof=1))
    pooled = np.sqrt(((len(a) - 1) * var_a + (len(b) - 1) * var_b) / (len(a) + len(b) - 2))
    cohens_d = (mean_b - mean_a) / pooled if pooled > 0 else None
    standard_error = np.sqrt(var_a / len(a) + var_b / len(b))
    welch_t = (mean_b - mean_a) / standard_error if standard_error > 0 else None
    df_numerator = (var_a / len(a) + var_b / len(b)) ** 2
    df_denominator = ((var_a / len(a)) ** 2 / (len(a) - 1) +
                      (var_b / len(b)) ** 2 / (len(b) - 1))
    welch_df = df_numerator / df_denominator if df_denominator > 0 else None
    return {
        "status": "computed",
        "numeric_column": numeric_column,
        "group_column": group_column,
        "groups": {
            name_a: {"count": int(len(a)), "mean": mean_a, "std_sample": float(np.std(a, ddof=1))},
            name_b: {"count": int(len(b)), "mean": mean_b, "std_sample": float(np.std(b, ddof=1))},
        },
        "mean_difference_b_minus_a": float(mean_b - mean_a),
        "cohens_d_b_minus_a": None if cohens_d is None else float(cohens_d),
        "welch_t": None if welch_t is None else float(welch_t),
        "welch_df": None if welch_df is None else float(welch_df),
        "p_value": None,
        "limitations": [
            "효과 크기는 기술·검정용이며 가설 검정의 독립성은 확인되지 않았습니다.",
            "P-value는 현재 구현 범위에서 계산하지 않았으며, 동일 단위·측정 시점·독립 반복 관측 전제와 잔차 분포를 별도 검토해야 합니다.",
        ],
    }


def operating_area_analysis(frame, x_column, y_column, bins=10):
    """Row-level two-variable operating-area density and mean summaries without requiring Timestamp."""
    if x_column not in frame or y_column not in frame:
        raise ValueError("운전영역 분석 컬럼이 없습니다.")
    x = pd.to_numeric(frame[x_column], errors="coerce").replace([np.inf, -np.inf], np.nan)
    y = pd.to_numeric(frame[y_column], errors="coerce").replace([np.inf, -np.inf], np.nan)
    valid = pd.DataFrame({"x": x, "y": y}).dropna()
    if len(valid) < 2:
        return {"status": "unknown", "valid_count": int(len(valid)), "bins": [], "limitations": ["유효 관측 수가 부족합니다."]}
    x_bin_count = min(int(bins), len(valid["x"].drop_duplicates()))
    y_bin_count = min(int(bins), len(valid["y"].drop_duplicates()))
    if x_bin_count < 1 or y_bin_count < 1:
        return {"status": "unknown", "valid_count": int(len(valid)), "bins": [], "limitations": ["분할 가능한 유효값이 부족합니다."]}
    x_edges = np.histogram_bin_edges(valid["x"].to_numpy(dtype=float), bins=x_bin_count)
    y_edges = np.histogram_bin_edges(valid["y"].to_numpy(dtype=float), bins=y_bin_count)
    counts, _, _ = np.histogram2d(valid["x"].to_numpy(dtype=float), valid["y"].to_numpy(dtype=float),
                                  bins=[x_edges, y_edges])
    occupied = []
    for i in range(counts.shape[0]):
        for j in range(counts.shape[1]):
            count = int(counts[i, j])
            if count:
                occupied.append({
                    "x_min": float(x_edges[i]), "x_max": float(x_edges[i + 1]),
                    "y_min": float(y_edges[j]), "y_max": float(y_edges[j + 1]),
                    "count": count,
                })
    return {
        "status": "computed",
        "x_column": x_column,
        "y_column": y_column,
        "valid_count": int(len(valid)),
        "occupied_bins": occupied,
        "limitations": [
            "관측 행의 운전영역 밀도이며 시간 순서나 공정 체류시간을 나타내지 않습니다.",
            "빈도가 우선순위 또는 고장 위험을 의미하지 않습니다.",
        ],
    }


def product_conditional_statistics(frame, numeric_column, product_column):
    if numeric_column not in frame or product_column not in frame:
        raise ValueError("제품 유형 또는 수치 분석 컬럼이 없습니다.")
    return group_statistics(frame, numeric_column, product_column)


def blind_track_review(frame, profile):
    """Verify that labels and identifiers are absent from blind feature and evidence scope."""
    label_roles = {"Label", "Target Label", "Auxiliary Label"}
    excluded_roles = {"Identifier", "Product ID", "Equipment ID", "Lot ID", "Index", "Source"}
    roles = {column["column"]: column.get("role") for column in profile.get("columns", [])}
    columns = set(frame.columns)
    feature_columns = set(profile.get("feature_columns", profile.get("signal_columns", [])))
    leak_columns = feature_columns & {
        name for name, role in roles.items()
        if role in label_roles or role in excluded_roles
    }
    profile_leakage = set(profile.get("excluded_features", []))
    label_columns = set()
    for entry in profile.get("label_audit", {}).get("distributions", []):
        label_columns.add(entry["column"])
    invalid_features = sorted(columns & (profile_leakage | label_columns) & feature_columns)
    return {
        "status": "passed" if not leak_columns and not invalid_features else "failed",
        "feature_columns": sorted(feature_columns),
        "label_columns": sorted(label_columns),
        "excluded_features": sorted(profile_leakage),
        "invalid_blind_features": sorted(set(leak_columns) | set(invalid_features)),
        "public_fault_rules_used": False,
        "limitations": [
            "이 검사는 컬럼 범위 격리만 확인하며 라벨이 파생변수로 간접 유입되지 않았는지는 별도 데이터 계보 검증이 필요합니다.",
        ],
    }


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
