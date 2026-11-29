import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.intelligence_core import compare_reference_metrics


def pearson_spearman(frame, left, right):
    valid = frame[[left, right]].dropna()
    pearson = float(valid[left].corr(valid[right], method="pearson"))
    spearman = float(valid[left].rank().corr(valid[right].rank(), method="pearson"))
    return {"valid_count": len(valid), "pearson": pearson, "spearman": spearman}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("csv", nargs="?", default="projects/EXP-AI4I/datasets/dataset_508d82b59cd0/raw/source.csv")
    parser.add_argument("--tolerance", type=float, default=1e-6)
    parser.add_argument("--evidence", help="ARC Evidence JSON to compare automatically")
    parser.add_argument("--fail-on-mismatch", action="store_true")
    parser.add_argument("--output", help="Write verification JSON to this path")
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
    if args.evidence:
        evidence_payload = json.loads(Path(args.evidence).read_text(encoding="utf-8"))
        evidence_items = evidence_payload.get("evidence", [])
        evidence_payload_sha = evidence_payload.get("source_sha256")
        if not evidence_payload_sha:
            print("Evidence source SHA-256 is missing")
            raise SystemExit(2)
        evidence_payload_dataset_version = evidence_payload.get("dataset_version")
        evidence_payload_attribute_version = evidence_payload.get("attribute_profile_version")
        if evidence_payload_dataset_version is None:
            print("Evidence dataset version is missing")
            raise SystemExit(2)
        if evidence_payload_attribute_version is None:
            print("Evidence attribute profile version is missing")
            raise SystemExit(2)
        arc_values = {}
        evidence_dataset_versions = set()
        evidence_attribute_versions = set()
        for item in evidence_items:
            if not item.get("source_sha256"):
                print("Evidence source SHA-256 is missing")
                raise SystemExit(2)
            if item["source_sha256"] != evidence_payload_sha or item["source_sha256"] != result["source_sha256"]:
                print("Evidence source SHA-256 mismatch")
                raise SystemExit(2)
            if item.get("dataset_version") is None or item["dataset_version"] != evidence_payload_dataset_version:
                print("Evidence dataset version mismatch")
                raise SystemExit(2)
            if item.get("attribute_profile_version") is None or item["attribute_profile_version"] != evidence_payload_attribute_version:
                print("Evidence attribute profile version mismatch")
                raise SystemExit(2)
            evidence_dataset_versions.add(item.get("dataset_version"))
            evidence_attribute_versions.add(item.get("attribute_profile_version"))
            computed = item.get("computed_result", {})
            method_id = item.get("method_id")
            if method_id == "EDA-UNIVARIATE":
                variable = "Rotational speed [rpm]"
                arc_values["rotational_speed_mean"] = computed["variables"][variable]["mean"]
                arc_values["rotational_speed_median"] = computed["variables"][variable]["median"]
                arc_values["torque_mean"] = computed["variables"]["Torque [Nm]"]["mean"]
            if method_id == "EDA-RELATIONSHIP":
                for pair in computed.get("pairs", []):
                    names = pair["left"] + " / " + pair["right"]
                    if names == "Air temperature [K] / Process temperature [K]":
                        arc_values["temperature_pair_pearson"] = pair["pearson"]
                        arc_values["temperature_pair_spearman"] = pair["spearman"]
                    if names == "Rotational speed [rpm] / Torque [Nm]":
                        arc_values["rpm_torque_pearson"] = pair["pearson"]
                        arc_values["rpm_torque_spearman"] = pair["spearman"]
            if method_id == "PHYSICAL-MECHANICAL-POWER":
                arc_values["mechanical_power_mean"] = computed["mean"]
                arc_values["mechanical_power_median"] = computed["median"]
            if method_id == "PHYSICAL-TEMPERATURE-DIFF":
                arc_values["temperature_difference_mean"] = computed["mean"]
        reference_values = {
            "rotational_speed_mean": variables["Rotational speed [rpm]"]["mean"],
            "rotational_speed_median": variables["Rotational speed [rpm]"]["median"],
            "torque_mean": variables["Torque [Nm]"]["mean"],
            "temperature_pair_pearson": result["relationships"]["Air temperature [K] / Process temperature [K]"]["pearson"],
            "temperature_pair_spearman": result["relationships"]["Air temperature [K] / Process temperature [K]"]["spearman"],
            "rpm_torque_pearson": result["relationships"]["Rotational speed [rpm] / Torque [Nm]"]["pearson"],
            "rpm_torque_spearman": result["relationships"]["Rotational speed [rpm] / Torque [Nm]"]["spearman"],
            "mechanical_power_mean": result["mechanical_power"]["mean"],
            "mechanical_power_median": result["mechanical_power"]["median"],
            "temperature_difference_mean": result["temperature_difference_k"]["mean"],
        }
        tolerances = {
            key: {"absolute": args.tolerance, "relative": args.tolerance}
            for key in reference_values
        }
        verification = compare_reference_metrics(
            arc_values,
            reference_values,
            tolerances,
            result["source_sha256"],
            evidence_payload_sha,
        )
        result["verification"] = verification
        if args.fail_on_mismatch and verification["status"] != "PASS":
            payload = json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True)
            if args.output:
                Path(args.output).parent.mkdir(parents=True, exist_ok=True)
                Path(args.output).write_text(payload, encoding="utf-8")
            print(payload)
            raise SystemExit(2)
    if args.output:
        payload = json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True)
        Path(args.output).parent.mkdir(parents=True, exist_ok=True)
        Path(args.output).write_text(payload, encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
