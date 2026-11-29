import uuid


def evaluate_rule(rule, conditions):
    op = rule.get("op")
    if op == "is":
        condition_id = rule["id"]
        actual = conditions.get(condition_id, "UNKNOWN")
        return actual == rule["value"], condition_id
    if op == "known":
        condition_id = rule["id"]
        actual = conditions.get(condition_id)
        return actual not in (None, "", "UNKNOWN"), condition_id
    if op in {"gte", "gt"}:
        condition_id = rule["id"]
        actual = conditions.get(condition_id)
        try:
            passed = actual >= rule["value"] if op == "gte" else actual > rule["value"]
        except (TypeError, ValueError):
            passed = False
        return passed, condition_id
    if op == "or":
        results = [evaluate_rule(item, conditions) for item in rule.get("rules", [])]
        passed = any(item[0] for item in results)
        return passed, ",".join(item[1] for item in results)
    if op == "and":
        results = [evaluate_rule(item, conditions) for item in rule.get("rules", [])]
        passed = all(item[0] for item in results)
        return passed, ",".join(item[1] for item in results)
    return False, rule.get("id", op)


def classify_rule_result(passed, conditions, rule):
    condition_id = rule.get("id", rule.get("op", "rule"))
    actual = conditions.get(condition_id)
    if not passed:
        if actual in (None, "", "UNKNOWN"):
            return "unknown"
        return "failed"
    return "passed"


def evaluate_method(method, conditions, evidence_ids=None, rule_version="arc-exp001-v1"):
    evidence_ids = evidence_ids or []
    required = method.get("requiredRules", [])
    recommended = method.get("recommendedRules", [])
    blocking = method.get("blockingRules", []) or method.get("blockedRules", [])
    applicability = conditions.get("applicable", "UNKNOWN")

    if applicability in ("NO", "NOT_APPLICABLE"):
        status = "NOT_APPLICABLE"
        return {
            "decision_id": "DEC-" + str(uuid.uuid4()),
            "method_id": method["id"],
            "method_name": method.get("name", method["id"]),
            "decision_status": status,
            "analysis_goal": conditions.get("goal", "explore"),
            "related_columns": conditions.get("related_columns", []),
            "referenced_evidence_ids": evidence_ids,
            "rule_version": rule_version,
            "passed_conditions": [],
            "failed_conditions": [],
            "unknown_conditions": [],
            "recommendation_reasons": [],
            "blocking_reasons": [],
            "limitations": method.get("interpretationLimitations", ["현재 데이터셋과 관측 대상에 적용할 수 없습니다."]),
            "alternative_methods": method.get("alternativeMethods", []),
            "next_actions": [],
        }

    # D07 is two scopes: static operating-regime clustering and temporal change-point
    # analysis.  A confirmed non-time-series dataset may use the former; only the
    # temporal branch requires time_series=YES.
    if method["id"] == "D07" and conditions.get("time_series") == "NO":
        required = [rule for rule in required if rule.get("id") != "time_series"]

    def evaluate_rules(rules):
        passed = []
        failed = []
        unknown = []
        for rule in rules:
            ok, condition_ids = evaluate_rule(rule, conditions)
            ids = condition_ids.split(",") if isinstance(condition_ids, str) else [str(condition_ids)]
            for condition_id in ids:
                actual = conditions.get(condition_id)
                if ok:
                    passed.append(condition_id)
                elif actual in (None, "", "UNKNOWN"):
                    unknown.append(condition_id)
                else:
                    failed.append(condition_id)
        return {"passed": sorted(set(passed)), "failed": sorted(set(failed)), "unknown": sorted(set(unknown))}

    required_result = evaluate_rules(required)
    recommended_result = evaluate_rules(recommended)
    blocking_result = evaluate_rules(blocking)

    if required_result["failed"] or blocking_result["failed"]:
        status = "BLOCKED"
    elif required_result["unknown"] or blocking_result["unknown"]:
        status = "UNKNOWN"
    elif recommended_result["unknown"]:
        status = "CONDITIONAL"
    elif required_result["unknown"]:
        status = "UNKNOWN"
    elif not required_result["passed"] and required:
        status = "UNKNOWN"
    else:
        status = "RECOMMENDED"

    return {
        "decision_id": "DEC-" + str(uuid.uuid4()),
        "method_id": method["id"],
        "method_name": method.get("name", method["id"]),
        "decision_status": status,
        "analysis_goal": conditions.get("goal", "explore"),
        "related_columns": conditions.get("related_columns", []),
        "referenced_evidence_ids": evidence_ids,
        "rule_version": rule_version,
        "passed_conditions": sorted(set(required_result["passed"] + recommended_result["passed"])),
        "failed_conditions": sorted(set(required_result["failed"] + blocking_result["failed"])),
        "unknown_conditions": sorted(set(required_result["unknown"] + recommended_result["unknown"] + blocking_result["unknown"])),
        "recommendation_reasons": [] if status != "RECOMMENDED" else ["필수 조건을 충족했으며 확인된 필수 위반이 없습니다."],
        "blocking_reasons": ["필수조건 위반 또는 명시적 차단조건이 있습니다."] if status == "BLOCKED" else [],
        "limitations": method.get("interpretationLimitations", ["추가 독립 검증 전 물리적 해석을 확정하지 않습니다."]),
        "alternative_methods": method.get("alternativeMethods", []),
        "next_actions": [],
    }
