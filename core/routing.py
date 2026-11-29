from core.decision import evaluate_method


def concrete_next_action(method, decision, conditions, evidence_ids):
    method_id = method["id"]
    status = decision["decision_status"]
    columns = conditions.get("related_columns", [])
    target = ", ".join(columns) if columns else "대상 컬럼"
    if status == "BLOCKED":
        if "time_series" in decision["failed_conditions"]:
            return "진동 원파형과 실제 취득 샘플링 주파수가 없으므로 물리적 Hz 기반 진단은 보류한다."
        if "quality_data" in decision["failed_conditions"]:
            return "규격 상한과 하한 및 공정 품질 데이터가 확보된 뒤 Cpk 평가를 검토한다."
        return f"{method_id}의 필수조건을 확인하고 명시적 차단 사유를 해소한 뒤 재평가한다."
    if status == "NOT_APPLICABLE":
        return f"현재 데이터 구조와 관측 대상에 {method.get('name', method_id)}가 적용되지 않으므로 후보에서 제외한다."
    if status == "UNKNOWN":
        unknown = ", ".join(decision["unknown_conditions"]) if decision["unknown_conditions"] else "필수 정보"
        return f"{target}에 대해 미확인 조건({unknown})의 출처와 근거를 확인한다."
    if status == "CONDITIONAL":
        unknown = ", ".join(decision["unknown_conditions"]) if decision["unknown_conditions"] else "권장 조건"
        return f"{target}의 {unknown}를 확인한 뒤 조건부 실행을 승인한다."
    if evidence_ids:
        return f"{target}를 사용해 {method.get('name', method_id)}를 실행하고 Evidence ID와 미수행 한계를 기록한다."
    return f"{target}의 물리량·단위·관측 대응을 확인한 뒤 {method.get('name', method_id)}를 실행한다."


def build_routes(methods, conditions, evidence_by_method=None, rule_version="arc-exp001-v1"):
    evidence_by_method = evidence_by_method or {}
    routes = []
    for priority, method in enumerate(methods, start=1):
        evidence_items = evidence_by_method.get(method["id"], [])
        evidence_ids = [
            item if isinstance(item, str) else item.get("evidence_id")
            for item in evidence_items
        ]
        target_columns = sorted({
            name
            for item in evidence_items if isinstance(item, dict)
            for name in item.get("target_column_names", [])
        }) or conditions.get("related_columns", [])
        target_column_ids = sorted({
            cid
            for item in evidence_items if isinstance(item, dict)
            for cid in item.get("target_column_ids", [])
        })
        route_conditions = dict(conditions)
        route_conditions["related_columns"] = target_columns
        route_conditions["target_column_ids"] = target_column_ids
        decision = evaluate_method(method, route_conditions, evidence_ids, rule_version)
        if decision["decision_status"] == "BLOCKED":
            route_status = "blocked"
        elif decision["decision_status"] == "NOT_APPLICABLE":
            route_status = "not_applicable"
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
            "target_columns": target_columns,
            "target_column_ids": target_column_ids,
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
            "next_action": concrete_next_action(method, decision, conditions, evidence_ids),
            "decision": decision,
        })
    status_priority = {"recommended": 0, "conditional": 1, "unknown": 2, "blocked": 3, "not_applicable": 4}
    routes.sort(key=lambda route: (status_priority[route["route_status"]], route["priority"]))
    for priority, route in enumerate(routes, start=1):
        route["priority"] = priority
    return routes
