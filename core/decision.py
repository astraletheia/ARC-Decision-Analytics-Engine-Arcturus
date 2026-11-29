import uuid


def evaluate_rule_tri(rule, conditions):
    op = rule.get("op")
    if op in {"is", "eq"}:
        condition_id = rule["id"]
        actual = conditions.get(condition_id, "UNKNOWN")
        if actual in (None, "", "UNKNOWN"):
            return "UNKNOWN", condition_id
        matched = actual == rule.get("value")
        return ("TRUE" if matched else "FALSE"), condition_id
    if op == "known":
        condition_id = rule["id"]
        actual = conditions.get(condition_id)
        if actual in (None, "", "UNKNOWN"):
            return "UNKNOWN", condition_id
        return "TRUE", condition_id
    if op in {"gte", "gt", "lte", "lt", "between"}:
        condition_id = rule["id"]
        actual = conditions.get(condition_id)
        if actual in (None, "", "UNKNOWN"):
            return "UNKNOWN", condition_id
        try:
            if op == "gte":
                matched = actual >= rule["value"]
            elif op == "gt":
                matched = actual > rule["value"]
            elif op == "lte":
                matched = actual <= rule["value"]
            elif op == "lt":
                matched = actual < rule["value"]
            else:
                matched = rule["min"] <= actual <= rule["max"]
            return ("TRUE" if matched else "FALSE"), condition_id
        except (TypeError, ValueError):
            return "UNKNOWN", condition_id
    if op == "or":
        values = [evaluate_rule_tri(item, conditions) for item in rule.get("rules", [])]
        states = [value for value, _ in values]
        if "TRUE" in states:
            state = "TRUE"
        elif "UNKNOWN" in states:
            state = "UNKNOWN"
        else:
            state = "FALSE"
        return state, ",".join(ids for _, ids in values)
    if op == "and":
        values = [evaluate_rule_tri(item, conditions) for item in rule.get("rules", [])]
        states = [value for value, _ in values]
        if "FALSE" in states:
            state = "FALSE"
        elif "UNKNOWN" in states:
            state = "UNKNOWN"
        else:
            state = "TRUE"
        return state, ",".join(ids for _, ids in values)
    if op == "not":
        state, condition_ids = evaluate_rule_tri(rule["rule"], conditions)
        return ({"TRUE": "FALSE", "FALSE": "TRUE", "UNKNOWN": "UNKNOWN"}[state], condition_ids)
    if op == "method":
        condition_id = "method_" + rule["id"]
        actual = conditions.get(condition_id)
        if actual in (None, "", "UNKNOWN"):
            return "UNKNOWN", condition_id
        return ("TRUE" if actual == "READY" else "FALSE"), condition_id
    if op == "if":
        when, _ = evaluate_rule_tri(rule["when"], conditions)
        if when == "UNKNOWN":
            then_state, then_ids = evaluate_rule_tri(rule["then"], conditions)
            else_state, else_ids = evaluate_rule_tri(rule["else"], conditions)
            return ("UNKNOWN" if then_state != else_state else then_state,
                    then_ids + "," + else_ids)
        branch = rule["then"] if when == "TRUE" else rule["else"]
        return evaluate_rule_tri(branch, conditions)
    if op == "const":
        return ("TRUE" if rule.get("value") in ("YES", "TRUE", True) else
                "FALSE" if rule.get("value") in ("NO", "FALSE", False) else "UNKNOWN",
                rule.get("id", "const"))
    return "UNKNOWN", rule.get("id", op)


def evaluate_rule_trace(rule, conditions):
    """Return aggregate tri-state plus individual leaf/branch trace."""
    state, condition_ids = evaluate_rule_tri(rule, conditions)
    op = rule.get("op")
    children = []
    if op in {"and", "or"}:
        children = [evaluate_rule_trace(child, conditions) for child in rule.get("rules", [])]
    elif op == "not":
        children = [evaluate_rule_trace(rule["rule"], conditions)]
    elif op == "if":
        when = evaluate_rule_trace(rule["when"], conditions)
        then = evaluate_rule_trace(rule["then"], conditions)
        otherwise = evaluate_rule_trace(rule["else"], conditions)
        children = [when, then, otherwise]

    condition_ids_list = sorted(set(condition_ids.split(","))) if isinstance(condition_ids, str) else []
    leaf_states = {}
    def exact_leaf_states(node):
        op = node.get("op")
        if op in {"and", "or"}:
            result = {}
            for child in node.get("rules", []):
                result.update(exact_leaf_states(child))
            return result
        if op == "not":
            return exact_leaf_states(node["rule"])
        if op == "if":
            result = exact_leaf_states(node["when"])
            result.update(exact_leaf_states(node["then"]))
            result.update(exact_leaf_states(node["else"]))
            return result
        cid = node.get("id")
        if cid:
            actual = conditions.get(cid)
            if actual in (None, "", "UNKNOWN"):
                result = "UNKNOWN"
            else:
                child_state, _ = evaluate_rule_tri(node, conditions)
                result = child_state
            return {cid: result}
        return {}
    exact = exact_leaf_states(rule)
    for condition_id in condition_ids_list:
        if not condition_id:
            continue
        leaf_states[condition_id] = exact.get(condition_id, "UNKNOWN")
    return {
        "op": op,
        "state": state,
        "condition_ids": condition_ids_list,
        "leaf_states": leaf_states,
        "children": children,
        "rule": rule,
    }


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
            "rule_traces": {"required": [], "recommended": [], "blocking": []},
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

    def evaluate_rules(rules, role="required"):
        passed = []
        failed = []
        unknown = []
        aggregate_states = []
        rule_traces = []
        for rule in rules:
            state, condition_ids = evaluate_rule_tri(rule, conditions)
            trace = evaluate_rule_trace(rule, conditions)
            leaf_states = trace["leaf_states"]
            aggregate_state = trace["state"]
            aggregate_states.append(aggregate_state)
            rule_traces.append({
                "role": role,
                "aggregate_state": aggregate_state,
                "leaf_states": trace["leaf_states"],
                "children": trace["children"],
                "rule": rule,
            })
            for condition_id in sorted(leaf_states):
                leaf_state = leaf_states[condition_id]
                if role == "blocking":
                    if leaf_state == "TRUE":
                        if aggregate_state == "TRUE":
                            failed.append(condition_id)
                    elif leaf_state == "FALSE":
                        passed.append(condition_id)
                    else:
                        unknown.append(condition_id)
                elif leaf_state == "TRUE":
                    if aggregate_state == "TRUE":
                        passed.append(condition_id)
                elif leaf_state == "FALSE":
                    if aggregate_state == "FALSE":
                        failed.append(condition_id)
                else:
                    unknown.append(condition_id)
        return {
            "passed": sorted(set(passed)),
            "failed": sorted(set(failed)),
            "unknown": sorted(set(unknown)),
            "aggregate_states": aggregate_states,
            "rule_traces": rule_traces,
        }

    required_result = evaluate_rules(required, "required")
    recommended_result = evaluate_rules(recommended, "recommended")
    blocking_result = evaluate_rules(blocking, "blocking")

    required_failed = "FALSE" in required_result["aggregate_states"]
    required_unknown = "UNKNOWN" in required_result["aggregate_states"]
    blocking_active = "TRUE" in blocking_result["aggregate_states"]
    blocking_unknown = "UNKNOWN" in blocking_result["aggregate_states"]
    recommended_failed = "FALSE" in recommended_result["aggregate_states"]
    recommended_unknown = "UNKNOWN" in recommended_result["aggregate_states"]

    if required_failed or blocking_active:
        status = "BLOCKED"
    elif required_unknown or blocking_unknown:
        status = "UNKNOWN"
    elif recommended_failed or recommended_unknown:
        status = "CONDITIONAL"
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
        "rule_traces": {
            "required": required_result["rule_traces"],
            "recommended": recommended_result["rule_traces"],
            "blocking": blocking_result["rule_traces"],
        },
        "recommendation_reasons": [] if status != "RECOMMENDED" else ["필수 조건을 충족했으며 확인된 필수 위반이 없습니다."],
        "blocking_reasons": ["필수조건 위반 또는 명시적 차단조건이 있습니다."] if status == "BLOCKED" else [],
        "limitations": method.get("interpretationLimitations", ["추가 독립 검증 전 물리적 해석을 확정하지 않습니다."]),
        "alternative_methods": method.get("alternativeMethods", []),
        "next_actions": [],
    }
