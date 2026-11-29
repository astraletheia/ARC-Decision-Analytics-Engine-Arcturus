import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import pandas as pd

from core.audit_bridge import conditions
from core.evidence import create_evidence
from core.registry_loader import load_registry
from core.routing import build_routes
from core.intelligence_core import (
    blind_analysis_context,
    discover_methods,
    match_evidence_to_methods,
)
from data_engine.eda import (
    blind_track_review,
    effect_comparison,
    operating_area_analysis,
    relationship_analysis,
    univariate,
)
from engineering.features import mechanical_power, temperature_difference


DATASET = ROOT / "projects" / "EXP-AI4I" / "datasets" / "dataset_508d82b59cd0"
PROFILE_PATH = DATASET / "profiles" / "3359123ad26140ada7b1345e0c2820d3.json"
OUTPUT = ROOT / "docs" / "experiments" / "ARC-EXP-001" / "actual_exp001_evidence.json"


def column_ids(profile, columns):
    source_sha = profile["source_sha256"]
    return [
        hashlib.sha256((source_sha + "\0" + column).encode()).hexdigest()[:24]
        for column in columns
    ]


def main():
    frame = pd.read_csv(DATASET / "raw" / "source.csv")
    profile = json.loads(PROFILE_PATH.read_text(encoding="utf-8"))
    evidence = []

    def add(method_id, result, columns, parameters, limitations, analysis_track="label-assisted"):
        evidence.append(create_evidence(
            method_id,
            "1",
            "dataset_508d82b59cd0",
            0,
            profile.get("attribute_profile", {}).get("version", 0),
            profile["source_sha256"],
            column_ids(profile, columns),
            "dataset",
            parameters,
            len(frame),
            result,
            applicable_scope="AI4I 10,000-row tabular rows",
            limitations=limitations,
            analysis_track=analysis_track,
            target_column_names=columns,
        ))

    add(
        "EDA-UNIVARIATE",
        univariate(frame, ["Rotational speed [rpm]", "Torque [Nm]", "Tool wear [min]"]),
        ["Rotational speed [rpm]", "Torque [Nm]", "Tool wear [min]"],
        {"columns": ["Rotational speed [rpm]", "Torque [Nm]", "Tool wear [min]"]},
        ["극단값 후보는 고장 원인으로 해석하지 않습니다."],
        "blind",
    )
    add(
        "EDA-RELATIONSHIP",
        relationship_analysis(frame, ["Rotational speed [rpm]", "Torque [Nm]", "Air temperature [K]", "Process temperature [K]"]),
        ["Rotational speed [rpm]", "Torque [Nm]", "Air temperature [K]", "Process temperature [K]"],
        {"method": "pairwise-complete Pearson and Spearman"},
        ["상관계수는 인과관계를 의미하지 않습니다."],
        "blind",
    )
    add(
        "OPERATING-AREA",
        operating_area_analysis(frame, "Rotational speed [rpm]", "Torque [Nm]", bins=10),
        ["Rotational speed [rpm]", "Torque [Nm]"],
        {"bins": 10},
        ["Timestamp가 없으므로 시간 기반 운전상태 분석이 아닙니다."],
        "blind",
    )
    power = mechanical_power(frame["Rotational speed [rpm]"], frame["Torque [Nm]"], "rpm", "Nm")
    add(
        "PHYSICAL-MECHANICAL-POWER",
        {"count": int(power.notna().sum()), "mean": float(power.mean()), "median": float(power.median()),
         "min": float(power.min()), "max": float(power.max())},
        ["Rotational speed [rpm]", "Torque [Nm]"],
        {"formula": "P=2*pi*N*T/60", "rpm_unit": "rpm", "torque_unit": "Nm"},
        ["계산된 후보 파생변수이며 고장 증거로 확정하지 않습니다."],
        "blind",
    )
    temperature_delta = temperature_difference(
        frame["Process temperature [K]"], frame["Air temperature [K]"], "K", "K"
    )
    add(
        "PHYSICAL-TEMPERATURE-DIFF",
        {"count": int(temperature_delta.notna().sum()), "mean": float(temperature_delta.mean()),
         "median": float(temperature_delta.median()), "min": float(temperature_delta.min()),
         "max": float(temperature_delta.max())},
        ["Process temperature [K]", "Air temperature [K]"],
        {"formula": "T2-T1", "units": "K-K"},
        ["계산된 후보 파생변수이며 공학적 고장 가설을 증명하지 않습니다."],
        "blind",
    )
    add(
        "LABEL-EFFECT-TRACK-A",
        effect_comparison(frame, "Torque [Nm]", "Machine failure"),
        ["Torque [Nm]", "Machine failure"],
        {"track": "label-assisted", "user_confirmation": "test/reference track only"},
        ["P-value 미계산; 관측 독립성 미확인; 공장 고장 규칙을 사용하지 않습니다."],
    )
    blind = blind_track_review(frame, profile)
    add(
        "BLIND-TRACK-REVIEW",
        blind,
        profile["feature_columns"],
        {"track": "blind", "exclude": ["labels", "auxiliary_labels", "identifiers"]},
        blind["limitations"],
        "blind",
    )

    route_conditions = conditions(profile)
    route_conditions["goal"] = "explore"
    route_conditions["related_columns"] = [
        "Rotational speed [rpm]",
        "Torque [Nm]",
        "Air temperature [K]",
        "Process temperature [K]",
    ]
    registry = load_registry()
    methods = {method["id"]: method for method in registry["methods"]}
    evidence_by_method = {
        "D06": [item["evidence_id"] for item in evidence if item["method_id"] in {"EDA-UNIVARIATE", "EDA-RELATIONSHIP"}],
        "D07": [item["evidence_id"] for item in evidence if item["method_id"] == "OPERATING-AREA"],
    }
    routes = build_routes(
        [methods[method_id] for method_id in ["D06", "D07", "V06", "S14", "S15"]],
        route_conditions,
        evidence_by_method,
        "arc-exp001-v1",
    )
    discovery = discover_methods(
        profile=profile,
        conditions=route_conditions,
        evidence=evidence,
        goal="explore",
        data_structure="tabular",
        physical_quantities=["rotational_speed", "torque", "temperature"],
        analysis_track="both",
    )
    evidence_matching = match_evidence_to_methods(evidence, registry=registry, conditions=route_conditions)
    blind_context = blind_analysis_context(profile, evidence, route_conditions)
    output = {
        "application_version": "0.1.2-dev",
        "source_sha256": profile["source_sha256"],
        "dataset_id": "dataset_508d82b59cd0",
        "evidence": evidence,
        "conditions": route_conditions,
        "method_discovery": discovery,
        "evidence_matching": evidence_matching,
        "blind_track": blind_context,
        "decision_trace": routes,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(output, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")
    version_output = ROOT / "docs" / "experiments" / "ARC-EXP-001" / "v0.1.2"
    version_output.mkdir(parents=True, exist_ok=True)
    (version_output / "METHOD_DISCOVERY.json").write_text(
        json.dumps(discovery, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8"
    )
    (version_output / "EVIDENCE_MATCHING.json").write_text(
        json.dumps(evidence_matching, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8"
    )
    (version_output / "DECISION_TRACE.json").write_text(
        json.dumps({"application_version": "0.1.2-dev", "routes": routes},
                   ensure_ascii=False, indent=2, sort_keys=True),
        encoding="utf-8",
    )
    print(json.dumps({
        "output": str(OUTPUT),
        "evidence_count": len(evidence),
        "blind_status": blind["status"],
        "routes": {route["method_id"]: route["decision_status"] for route in routes},
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
