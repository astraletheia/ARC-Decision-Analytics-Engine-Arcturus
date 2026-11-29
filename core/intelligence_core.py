from core.decision import evaluate_method
from core.registry_loader import load_registry


def evidence_type_for(evidence):
    if evidence.get("evidence_type"):
        return evidence["evidence_type"]
    method_id = str(evidence.get("method_id", "")).upper()
    if "RELATIONSHIP" in method_id:
        return "relationship"
    if "UNIVARIATE" in method_id:
        return "descriptive_statistics"
    if "OPERATING" in method_id:
        return "operating_area"
    if "TEMPERATURE" in method_id:
        return "temperature_difference"
    if "POWER" in method_id:
        return "mechanical_power"
    if "EFFECT" in method_id:
        return "effect_comparison"
    return "analysis_result"


def infer_physical_quantities(evidence):
    text = " ".join([
        str(evidence.get("method_id", "")),
        str(evidence.get("parameters", {})),
        " ".join(evidence.get("physical_quantities", [])),
    ]).casefold()
    quantities = set(evidence.get("physical_quantities", []))
    rules = [
        ("rotational_speed", "rotational speed", "rpm"),
        ("torque", "torque", "nm"),
        ("mechanical_power", "mechanical_power", "mechanical power"),
        ("temperature", "temperature", "temperatur"),
        ("tool_wear", "tool wear", "tool_wear"),
    ]
    for quantity, *markers in rules:
        if any(marker in text for marker in markers):
            quantities.add(quantity)
    return sorted(quantities)


def matching_evidence(method, evidence):
    evidence_types = set(method.get("requiredEvidenceTypes", []) + method.get("optionalEvidenceTypes", []))
    required_quantities = set(method.get("requiredPhysicalQuantities", []))
    method_id = method["id"]
    inferred = {
        "D06": {"descriptive_statistics", "effect_comparison"},
        "D07": {"operating_area", "relationship", "group_statistics"},
        "D08": {"operating_area", "relationship"},
    }
    expected_types = evidence_types or inferred.get(method_id, set())
    matches = []
    for item in evidence:
        if item.get("execution_status") not in (None, "computed"):
            continue
        if item.get("verification_status") in {"failed", "stale"}:
            continue
        evidence_track = item.get("analysis_track", "label-assisted")
        track = method.get("_analysis_track", "both")
        if track not in ("both", "all") and evidence_track != track:
            continue
        item_type = evidence_type_for(item)
        quantities = set(infer_physical_quantities(item))
        if expected_types and item_type not in expected_types:
            continue
        if required_quantities and quantities and not (required_quantities & quantities):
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
        method["_analysis_track"] = analysis_track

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
    for method in registry["methods"]:
        method["_analysis_track"] = analysis_track
        matches = matching_evidence(method, evidence)
        if matches:
            result.append({
                "method_id": method["id"],
                "method_name": method["name"],
                "supporting_evidence": [item["evidence_id"] for item in matches],
                "match_count": len(matches),
                "evidence_types": sorted({evidence_type_for(item) for item in matches}),
            })
    return {
        "status": "computed",
        "analysis_track": analysis_track,
        "matches": result,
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
