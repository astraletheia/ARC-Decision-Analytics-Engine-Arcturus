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
    engineering_knowledge_matches,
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

    def add(method_id, result, columns, parameters, limitations, analysis_track="label-assisted",
            evidence_type="analysis_result", physical_quantities=None):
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
            evidence_type=evidence_type,
            analysis_track=analysis_track,
            physical_quantities=physical_quantities,
            target_column_names=columns,
            target_column_ids=column_ids(profile, columns),
        ))

    add(
        "EDA-UNIVARIATE",
        univariate(frame, ["Rotational speed [rpm]", "Torque [Nm]", "Tool wear [min]"]),
        ["Rotational speed [rpm]", "Torque [Nm]", "Tool wear [min]"],
        {"columns": ["Rotational speed [rpm]", "Torque [Nm]", "Tool wear [min]"]},
        ["극단값 후보는 고장 원인으로 해석하지 않습니다."],
        "blind",
        "descriptive_statistics",
        ["rotational_speed", "torque", "tool_wear"],
    )
    add(
        "EDA-RELATIONSHIP",
        relationship_analysis(frame, ["Rotational speed [rpm]", "Torque [Nm]", "Air temperature [K]", "Process temperature [K]"]),
        ["Rotational speed [rpm]", "Torque [Nm]", "Air temperature [K]", "Process temperature [K]"],
        {"method": "pairwise-complete Pearson and Spearman"},
        ["상관계수는 인과관계를 의미하지 않습니다."],
        "blind",
        "relationship",
        ["rotational_speed", "torque", "temperature"],
    )
    add(
        "OPERATING-AREA",
        operating_area_analysis(frame, "Rotational speed [rpm]", "Torque [Nm]", bins=10),
        ["Rotational speed [rpm]", "Torque [Nm]"],
        {"bins": 10},
        ["Timestamp가 없으므로 시간 기반 운전상태 분석이 아닙니다."],
        "blind",
        "operating_area",
        ["rotational_speed", "torque"],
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
        "mechanical_power",
        ["mechanical_power", "rotational_speed", "torque"],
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
        "temperature_difference",
        ["temperature"],
    )
    add(
        "LABEL-EFFECT-TRACK-A",
        effect_comparison(frame, "Torque [Nm]", "Machine failure"),
        ["Torque [Nm]", "Machine failure"],
        {"track": "label-assisted", "user_confirmation": "test/reference track only"},
        ["P-value 미계산; 관측 독립성 미확인; 공장 고장 규칙을 사용하지 않습니다."],
        "label-assisted",
        "effect_comparison",
        ["torque"],
    )
    blind = blind_track_review(frame, profile)
    add(
        "BLIND-TRACK-REVIEW",
        blind,
        profile["feature_columns"],
        {"track": "blind", "exclude": ["labels", "auxiliary_labels", "identifiers"]},
        blind["limitations"],
        "blind",
        "blind_track_review",
        [],
    )

    route_conditions = conditions(profile)
    route_conditions["goal"] = "explore"
    route_conditions["dataset_id"] = "dataset_508d82b59cd0"
    route_conditions["source_sha256"] = profile["source_sha256"]
    route_conditions["dataset_version"] = 0
    route_conditions["attribute_profile_version"] = profile.get("attribute_profile", {}).get("version", 0)
    route_conditions["target_column_ids"] = column_ids(profile, [
        "Rotational speed [rpm]",
        "Torque [Nm]",
        "Air temperature [K]",
        "Process temperature [K]",
    ])
    route_conditions["target_column_ids"] = sorted({
        target_id
        for evidence_item in evidence
        for target_id in evidence_item.get("target_column_ids", [])
    })
    route_conditions["related_columns"] = [
        "Rotational speed [rpm]",
        "Torque [Nm]",
        "Air temperature [K]",
        "Process temperature [K]",
    ]
    registry = load_registry()
    methods = {method["id"]: method for method in registry["methods"]}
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
    evidence_by_method = {
        item["method_id"]: [
            evidence_item for evidence_item in evidence
            if evidence_item["evidence_id"] in item["supporting_evidence"]
        ]
        for item in evidence_matching["matches"]
    }
    discovered_ids = [
        item["method_id"] for item in discovery["candidates"]
        if item["discovery_status"] not in {"NOT_APPLICABLE"}
    ]
    routes = build_routes(
        [methods[method_id] for method_id in discovered_ids if method_id in methods],
        route_conditions,
        evidence_by_method,
        "arc-exp001-v1",
    )
    blind_context = blind_analysis_context(profile, evidence, route_conditions)
    knowledge_matches = engineering_knowledge_matches(blind_context["evidence"])
    blind_conditions = blind_context["conditions"]
    blind_evidence = blind_context["evidence"]
    label_evidence = [item for item in evidence if item.get("analysis_track") == "label-assisted"]
    blind_discovery = discover_methods(
        profile=profile,
        conditions=blind_conditions,
        evidence=blind_evidence,
        goal="explore",
        data_structure="tabular",
        physical_quantities=["rotational_speed", "torque", "temperature"],
        analysis_track="blind",
    )
    blind_matching = match_evidence_to_methods(
        blind_evidence, registry=registry, conditions=blind_conditions, analysis_track="blind"
    )
    blind_evidence_by_method = {
        item["method_id"]: [
            evidence_item for evidence_item in blind_evidence
            if evidence_item["evidence_id"] in item["supporting_evidence"]
        ]
        for item in blind_matching["matches"]
    }
    blind_method_ids = [
        item["method_id"] for item in blind_discovery["candidates"]
        if item["discovery_status"] != "NOT_APPLICABLE"
    ]
    blind_routes = build_routes(
        [methods[method_id] for method_id in blind_method_ids if method_id in methods],
        blind_conditions,
        blind_evidence_by_method,
        "arc-exp001-v1",
    )
    label_conditions = dict(route_conditions)
    label_conditions["analysis_track"] = "label-assisted"
    label_discovery = discover_methods(
        profile=profile,
        conditions=label_conditions,
        evidence=label_evidence,
        goal="explore",
        data_structure="tabular",
        physical_quantities=["torque"],
        analysis_track="label-assisted",
    )
    label_matching = match_evidence_to_methods(
        label_evidence, registry=registry, conditions=label_conditions, analysis_track="label-assisted"
    )
    label_evidence_by_method = {
        item["method_id"]: [
            evidence_item for evidence_item in label_evidence
            if evidence_item["evidence_id"] in item["supporting_evidence"]
        ]
        for item in label_matching["matches"]
    }
    label_method_ids = [
        item["method_id"] for item in label_discovery["candidates"]
        if item["discovery_status"] != "NOT_APPLICABLE"
    ]
    label_routes = build_routes(
        [methods[method_id] for method_id in label_method_ids if method_id in methods],
        label_conditions,
        label_evidence_by_method,
        "arc-exp001-v1",
    )
    output = {
        "application_version": "0.1.2-dev",
        "source_sha256": profile["source_sha256"],
        "dataset_id": "dataset_508d82b59cd0",
        "dataset_version": 0,
        "attribute_profile_version": profile.get("attribute_profile", {}).get("version", 0),
        "evidence": evidence,
        "conditions": route_conditions,
        "method_discovery": discovery,
        "evidence_matching": evidence_matching,
        "blind_track": blind_context,
        "engineering_knowledge": knowledge_matches,
        "decision_trace": routes,
        "label_assisted": {
            "context": label_conditions,
            "evidence": label_evidence,
            "method_discovery": label_discovery,
            "decision_trace": label_routes,
            "routing_report": label_routes,
        },
        "blind": {
            "context": blind_context,
            "evidence": blind_evidence,
            "method_discovery": blind_discovery,
            "evidence_matching": blind_matching,
            "decision_trace": blind_routes,
            "routing_report": blind_routes,
        },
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
    (version_output / "BLIND_TRACK_REPORT.json").write_text(
        json.dumps(output["blind"], ensure_ascii=False, indent=2, sort_keys=True),
        encoding="utf-8",
    )
    (version_output / "LABEL_ASSISTED_REPORT.json").write_text(
        json.dumps(output["label_assisted"], ensure_ascii=False, indent=2, sort_keys=True),
        encoding="utf-8",
    )
    (version_output / "ENGINEERING_KNOWLEDGE.json").write_text(
        json.dumps(knowledge_matches, ensure_ascii=False, indent=2, sort_keys=True),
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
