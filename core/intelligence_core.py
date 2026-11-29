import json
from pathlib import Path
from core.decision import evaluate_method
from core.registry_loader import load_registry


def evidence_type_for(evidence):
    if evidence.get("evidence_type"):
        return evidence["evidence_type"]
    return "UNDEFINED"


def infer_physical_quantities(evidence):
    return sorted(set(evidence.get("physical_quantities", [])))


EXPLICIT_MATCH_RULES = {
    "D06": {
        "evidence_types": {"descriptive_statistics", "effect_comparison", "group_statistics"},
        "required_physical_quantities": set(),
        "optional_physical_quantities": {"tool_wear", "rotational_speed", "torque", "temperature"},
    },
    "D07": {
        "evidence_types": {"operating_area", "relationship", "group_statistics"},
        "required_physical_quantities": set(),
        "optional_physical_quantities": {"rotational_speed", "torque", "temperature", "tool_wear"},
    },
    "D08": {
        "evidence_types": {"operating_area", "relationship"},
        "required_physical_quantities": set(),
        "optional_physical_quantities": {"rotational_speed", "torque"},
    },
    "V06": {
        "evidence_types": {"vibration_raw_segment", "modal_response"},
        "required_physical_quantities": {"vibration"},
    },
    "S14": {
        "evidence_types": {"uniform_time_series", "raw_waveform_segment"},
        "required_physical_quantities": {"vibration", "process_signal"},
    },
    "S15": {
        "evidence_types": {"time_series_segment", "descriptive_statistics"},
        "required_physical_quantities": {"process_signal"},
    },
    "Q02": {
        "evidence_types": {"group_statistics", "descriptive_statistics"},
        "required_physical_quantities": {"process_quality"},
    },
}


def matching_evidence(method, evidence):
    method_id = method["id"]
    rule = EXPLICIT_MATCH_RULES.get(method_id)
    if not rule:
        return []
    expected_types = set(rule.get("evidence_types", set()))
    required_quantities = set(rule.get("required_physical_quantities", set()))
    optional_quantities = set(rule.get("optional_physical_quantities", set()))
    matches = []
    method_track = method.get("_analysis_track", "both")
    for item in evidence:
        if item.get("execution_status") not in (None, "computed"):
            continue
        if item.get("verification_status") not in (None, "computed", "unverified", "verified"):
            continue
        if item.get("verification_status") in {"failed", "stale", "unverified"} and item.get("execution_status") == "computed":
            # Computed Evidence remains eligible only where verification is not failed/stale.
            pass
        evidence_track = item.get("analysis_track", "label-assisted")
        if method_track not in ("both", "all") and evidence_track != method_track:
            continue
        item_type = evidence_type_for(item)
        quantities = set(infer_physical_quantities(item))
        if item_type == "UNDEFINED" or item_type not in expected_types:
            continue
        if required_quantities and not required_quantities.issubset(quantities):
            continue
        if optional_quantities and quantities and not (optional_quantities & quantities):
            continue
        if not item.get("dataset_id") or not item.get("source_sha256"):
            continue
        if item.get("dataset_id") != method.get("_dataset_id"):
            continue
        if item.get("source_sha256") != method.get("_source_sha256"):
            continue
        if item.get("dataset_version") != method.get("_dataset_version"):
            continue
        if item.get("attribute_profile_version") != method.get("_attribute_profile_version"):
            continue
        target_ids = set(item.get("target_column_ids", []))
        if method_track in ("blind", "label-assisted") and target_ids and not target_ids.issubset(set(method.get("_target_column_ids", []))):
            continue
        matches.append(item)
    return matches


def discover_methods(profile=None, conditions=None, evidence=None, goal=None,
                     data_structure=None, physical_quantities=None,
                     analysis_track="both", registry=None):
    registry = registry or load_registry()
    evidence = evidence or []
    conditions = dict(conditions or {})
    goal = goal or conditions.get("goal", "explore")
    conditions["goal"] = goal
    conditions.setdefault("applicable", "YES")
    conditions.setdefault("related_columns", [])
    data_structure = data_structure or ((profile or {}).get("data_structure", {}) or {}).get("kind")
    physical_quantities = set(physical_quantities or [])
    dataset_id = conditions.get("dataset_id") or (profile or {}).get("dataset_id")
    source_sha256 = conditions.get("source_sha256") or (profile or {}).get("source_sha256")
    dataset_version = conditions.get("dataset_version")
    if dataset_version is None:
        dataset_version = (profile or {}).get("dataset_version", (profile or {}).get("workspace_identity", {}).get("data_version"))
    attribute_profile_version = conditions.get("attribute_profile_version")
    if attribute_profile_version is None:
        attribute_profile_version = (profile or {}).get("attribute_profile_version", (profile or {}).get("attribute_profile", {}).get("version"))
    target_column_ids = set((profile or {}).get("target_column_ids", []))
    if not target_column_ids:
        target_column_ids = set((profile or {}).get("target_column_ids", []))

    candidates = []
    excluded = []
    for method in registry["methods"]:
        purpose_tags = method.get("purposeTags", [])
        if purpose_tags and goal not in purpose_tags:
            item = {
                "method_id": method["id"],
                "method_name": method["name"],
                "discovery_status": "NOT_APPLICABLE",
                "reason": "analysis goal is outside method purpose tags",
            }
            excluded.append(item)
            continue

        method_conditions = dict(conditions)
        if data_structure in {"tabular", "product_lot"}:
            method_conditions.setdefault("time_series", "NO")
        method_conditions["_analysis_track"] = analysis_track
        method = dict(method)
        method["_analysis_track"] = analysis_track
        method["_dataset_id"] = dataset_id or (profile or {}).get("dataset_id")
        method["_source_sha256"] = source_sha256
        method["_dataset_version"] = dataset_version
        method["_attribute_profile_version"] = attribute_profile_version
        method["_target_column_ids"] = sorted(target_column_ids)

        evidence_matches = matching_evidence(method, evidence)
        evidence_ids = [item["evidence_id"] for item in evidence_matches]
        decision = evaluate_method(method, method_conditions, evidence_ids)
        route_status = decision["decision_status"]
        if route_status == "NOT_APPLICABLE":
            excluded.append({
                "method_id": method["id"],
                "method_name": method["name"],
                "discovery_status": "NOT_APPLICABLE",
                "reason": "current observation structure or applicable scope",
            })
        else:
            candidates.append({
                "method_id": method["id"],
                "method_name": method["name"],
                "discovery_status": route_status,
                "purpose": method.get("purpose"),
                "physical_quantities": sorted(physical_quantities),
                "supporting_evidence": evidence_ids,
                "passed_conditions": decision["passed_conditions"],
                "failed_conditions": decision["failed_conditions"],
                "unknown_conditions": decision["unknown_conditions"],
                "alternatives": method.get("alternatives", method.get("alternativeRoutes", [])),
                "expected_outputs": method.get("outputs", []),
            })
    priority = {"RECOMMENDED": 0, "CONDITIONAL": 1, "UNKNOWN": 2, "BLOCKED": 3, "NOT_APPLICABLE": 4}
    candidates.sort(key=lambda item: (priority[item["discovery_status"]], item["method_id"]))
    return {
        "status": "computed",
        "registry_method_count": len(registry["methods"]),
        "candidate_count": len(candidates),
        "excluded_count": len(excluded),
        "analysis_track": analysis_track,
        "candidates": candidates,
        "excluded": excluded,
    }


def match_evidence_to_methods(evidence, registry=None, conditions=None, analysis_track="both"):
    registry = registry or load_registry()
    conditions = dict(conditions or {})
    result = []
    no_match = []
    dataset_id = conditions.get("dataset_id")
    source_sha256 = conditions.get("source_sha256")
    dataset_version = conditions.get("dataset_version")
    attribute_profile_version = conditions.get("attribute_profile_version")
    target_column_ids = set(conditions.get("target_column_ids", []))
    for method in registry["methods"]:
        method = dict(method)
        method["_analysis_track"] = analysis_track
        method["_dataset_id"] = dataset_id
        method["_source_sha256"] = source_sha256
        method["_dataset_version"] = dataset_version
        method["_attribute_profile_version"] = attribute_profile_version
        method["_target_column_ids"] = sorted(target_column_ids)
        matches = matching_evidence(method, evidence)
        if matches:
            result.append({
                "method_id": method["id"],
                "method_name": method["name"],
                "supporting_evidence": [item["evidence_id"] for item in matches],
                "match_count": len(matches),
                "evidence_types": sorted({evidence_type_for(item) for item in matches}),
            })
        elif method["id"] not in EXPLICIT_MATCH_RULES:
            no_match.append({
                "method_id": method["id"],
                "discovery_status": "NO_MATCH",
                "reason": "No explicit Evidence Matching rule is registered.",
            })
        else:
            no_match.append({
                "method_id": method["id"],
                "discovery_status": "NO_MATCH",
                "reason": "No Evidence satisfied the explicit match rule and identity checks.",
            })
    return {
        "status": "computed",
        "analysis_track": analysis_track,
        "matches": result,
        "no_match": no_match,
        "matched_method_count": len(result),
        "no_match_method_count": len(no_match),
    }


def blind_analysis_context(profile, evidence, conditions):
    labels = set()
    for column in (profile or {}).get("label_audit", {}).get("distributions", []):
        labels.add(column["column"])
    labels.update((profile or {}).get("excluded_features", []))
    labelless_evidence = [
        item for item in evidence
        if item.get("analysis_track") != "label-assisted"
        and not (set(item.get("target_column_names", [])) & labels)
    ]
    labelfree_conditions = dict(conditions)
    for key in ("label_trusted", "normal_rows", "abnormal_rows", "labels"):
        labelfree_conditions.pop(key, None)
    labelfree_conditions["analysis_track"] = "blind"
    return {
        "status": "computed",
        "track": "blind",
        "excluded_labels": sorted(labels),
        "evidence": labelless_evidence,
        "conditions": labelfree_conditions,
    }


def engineering_knowledge_matches(evidence, knowledge_path=None):
    knowledge_path = knowledge_path or Path(__file__).resolve().parents[1] / "knowledge" / "engineering_knowledge.json"
    if not knowledge_path.is_file():
        return {"status": "UNKNOWN", "matches": [], "reason": "Engineering knowledge file is missing"}
    payload = json.loads(knowledge_path.read_text(encoding="utf-8"))
    matches = []
    for item in payload.get("items", []):
        required_quantities = set(item.get("input_physical_quantities", []))
        for evidence_item in evidence:
            if evidence_item.get("execution_status") not in (None, "computed"):
                continue
            if evidence_item.get("verification_status") in {"failed", "stale"}:
                continue
            quantities = set(evidence_item.get("physical_quantities", []))
            if required_quantities and required_quantities.issubset(quantities):
                matches.append({
                    "knowledge_id": item["knowledge_id"],
                    "domain": item["domain"],
                    "governing_equation": item.get("governing_equation"),
                    "required_units": item.get("required_units", []),
                    "required_conditions": item.get("required_conditions", []),
                    "applicable_scope": item.get("applicable_scope"),
                    "blocking_conditions": item.get("blocking_conditions", []),
                    "related_analysis_methods": item.get("related_analysis_methods", []),
                    "supporting_evidence_id": evidence_item["evidence_id"],
                    "verification_status": item.get("verification_status"),
                })
                break
    return {
        "status": "computed",
        "knowledge_version": payload.get("knowledge_version"),
        "matches": matches,
    }


def absolute_relative_error(arc_value, reference_value):
    if arc_value is None or reference_value is None:
        return None, None
    absolute = abs(float(arc_value) - float(reference_value))
    denominator = max(abs(float(reference_value)), 1e-12)
    relative = absolute / denominator
    return absolute, relative


def compare_reference_metrics(arc_values, reference_values, tolerances,
                              source_sha256=None, reference_sha256=None):
    rows = []
    failed = []
    for metric_id, tolerance in tolerances.items():
        arc_value = arc_values.get(metric_id)
        reference_value = reference_values.get(metric_id)
        absolute_tolerance = tolerance.get("absolute", 0.0)
        relative_tolerance = tolerance.get("relative", 0.0)
        if arc_value is None or reference_value is None:
            status = "MISSING"
            reason = "ARC 또는 Reference 결과가 없습니다."
            absolute = relative = None
            failed.append(metric_id)
        else:
            absolute, relative = absolute_relative_error(arc_value, reference_value)
            passed = absolute <= absolute_tolerance or relative <= relative_tolerance
            status = "PASS" if passed else "FAIL"
            reason = "" if passed else "허용 오차 초과"
            if not passed:
                failed.append(metric_id)
        rows.append({
            "metric_id": metric_id,
            "arc_value": arc_value,
            "reference_value": reference_value,
            "absolute_error": absolute,
            "relative_error": relative,
            "applied_tolerance": tolerance,
            "validation_status": status,
            "failure_reason": reason,
        })
    hash_status = "PASS" if source_sha256 and reference_sha256 and source_sha256 == reference_sha256 else "FAIL"
    if hash_status == "FAIL":
        failed.append("source_sha256")
    return {
        "status": "FAIL" if failed else "PASS",
        "source_sha256_status": hash_status,
        "failed_metrics": failed,
        "comparisons": rows,
    }
