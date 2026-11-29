import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd


def pearson_spearman(frame, left, right):
    valid = frame[[left, right]].dropna()
    pearson = float(valid[left].corr(valid[right], method="pearson"))
    spearman = float(valid[left].rank().corr(valid[right].rank(), method="pearson"))
    return {"valid_count": len(valid), "pearson": pearson, "spearman": spearman}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("csv", nargs="?", default="projects/EXP-AI4I/datasets/dataset_508d82b59cd0/raw/source.csv")
    parser.add_argument("--tolerance", type=float, default=1e-6)
    args = parser.parse_args()

    csv_path = Path(args.csv)
    raw = csv_path.read_bytes()
    frame = pd.read_csv(csv_path)
    label = "Machine failure"
    target = pd.to_numeric(frame[label], errors="coerce")

    rpm = "Rotational speed [rpm]"
    torque = "Torque [Nm]"
    power = 2 * np.pi * pd.to_numeric(frame[rpm]) * pd.to_numeric(frame[torque]) / 60
    delta = pd.to_numeric(frame["Process temperature [K]"]) - pd.to_numeric(frame["Air temperature [K]"])

    normal = target.eq(0)
    failure = target.eq(1)
    numeric_pairs = [
        ("Air temperature [K]", "Process temperature [K]"),
        (rpm, torque),
    ]
    variables = {}
    for column in ["Air temperature [K]", "Process temperature [K]", rpm, torque, "Tool wear [min]"]:
        values = pd.to_numeric(frame[column], errors="coerce").dropna()
        variables[column] = {
            "mean": float(values.mean()),
            "median": float(values.median()),
            "std": float(values.std(ddof=1)),
            "q1": float(values.quantile(0.25)),
            "q3": float(values.quantile(0.75)),
        }

    label_distribution = {
        str(key): int(value)
        for key, value in frame[label].value_counts(dropna=False).sort_index().items()
    }
    result = {
        "execution": "independent_reference",
        "source_sha256": hashlib.sha256(raw).hexdigest(),
        "source_bytes": len(raw),
        "row_count": len(frame),
        "column_count": len(frame.columns),
        "missing_cells": int(frame.isna().sum().sum()),
        "duplicate_rows": int(frame.duplicated().sum()),
        "label_distribution": label_distribution,
        "variables": variables,
        "relationships": {
            f"{left} / {right}": pearson_spearman(frame, left, right)
            for left, right in numeric_pairs
        },
        "failure_descriptive": {
            "rpm_normal_mean": float(frame.loc[normal, rpm].mean()),
            "rpm_failure_mean": float(frame.loc[failure, rpm].mean()),
            "torque_normal_mean": float(frame.loc[normal, torque].mean()),
            "torque_failure_mean": float(frame.loc[failure, torque].mean()),
            "tool_wear_normal_mean": float(frame.loc[normal, "Tool wear [min]"].mean()),
            "tool_wear_failure_mean": float(frame.loc[failure, "Tool wear [min]"].mean()),
        },
        "mechanical_power": {"mean": float(power.mean()), "median": float(power.median())},
        "temperature_difference_k": {"mean": float(delta.mean())},
        "tolerance": args.tolerance,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
