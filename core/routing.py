from core.decision import evaluate_method


def build_routes(methods, conditions, evidence_by_method=None, rule_version="arc-exp001-v1"):
    evidence_by_method = evidence_by_method or {}
    routes = []
    for priority, method in enumerate(methods, start=1):
        evidence_ids = evidence_by_method.get(method["id"], [])
        decision = evaluate_method(method, conditions, evidence_ids, rule_version)
        if decision["decision_status"] == "BLOCKED":
            route_status = "blocked"
        elif decision["decision_status"] == "UNKNOWN":
            route_status = "unknown"
        elif decision["decision_status"] == "CONDITIONAL":
            route_status = "conditional"
        else:
            route_status = "recommended"
        routes.append({
            "route_id": "RT-" + str(priority),
            "route_name": method.get("name", method["id"]),
            "method_id": method["id"],
            "analysis_objective": method.get("purpose", conditions.get("goal", "explore")),
            "target_columns": conditions.get("related_columns", []),
            "supporting_evidence": evidence_ids,
            "prerequisite_methods": method.get("prerequisites", []),
            "recommended_methods": [method["id"]] if route_status == "recommended" else [],
            "execution_order": priority,
            "priority": priority,
            "decision_status": decision["decision_status"],
            "route_status": route_status,
            "expected_outputs": method.get("expectedOutputs", []),
            "missing_information": decision["unknown_conditions"],
            "blocking_conditions": decision["failed_conditions"],
            "limitations": decision["limitations"],
            "alternative_route": decision["alternative_methods"],
            "next_action": "필수 조건을 확인하거나 대체 경로를 검토하세요." if route_status != "recommended" else "실행 가능성과 독립 검증 기준을 확인하세요.",
            "decision": decision,
        })
    status_priority = {"recommended": 0, "conditional": 1, "unknown": 2, "blocked": 3}
    routes.sort(key=lambda route: (status_priority[route["route_status"]], route["priority"]))
    for priority, route in enumerate(routes, start=1):
        route["priority"] = priority
    return routes
