import streamlit as st

from core.evidence import create_evidence
from core.routing import build_routes
from core.registry_loader import load_registry
from core.audit_bridge import conditions as audit_conditions
from core.intelligence_core import discover_methods, match_evidence_to_methods
from data_engine.eda import group_statistics, relationship_analysis, univariate
from data_engine.workspace import current_frame
from engineering.features import mechanical_power, shaft_frequency, temperature_difference


def _store_evidence(data, evidence):
    data.setdefault("evidence_registry", [])
    data["evidence_registry"].append(evidence)


def _create_ui_evidence(data, did, method_id, evidence_type, columns, quantities,
                        computed_result, parameters, result_type, track="blind"):
    profile = data.get("profile") or {}
    column_ids = data["working"]["column_ids"]
    target_ids = [column_ids[name] for name in columns if name in column_ids]
    if not target_ids:
        return None
    if not quantities:
        from core.attributes import effective
        attributes = data.get("attribute_profile") or {}
        quantities = []
        for name, cid in column_ids.items():
            if name not in columns:
                continue
            quantity = effective(attributes, cid, "physical_quantity")
            if quantity:
                quantities.append(str(quantity).casefold().replace(" ", "_"))
    return create_evidence(
        method_id,
        "1",
        did,
        data.get("working", {}).get("version", 0),
        data.get("attribute_profile", {}).get("version", 0),
        profile.get("source_sha256", data["metadata"]["sha256"]),
        target_ids,
        "dataset",
        parameters,
        len(current_frame(data)),
        computed_result,
        applicable_scope="선택된 데이터 컬럼",
        limitations=["계산 완료는 공학적 해석 검증과 고장 원인 검증을 뜻하지 않습니다."],
        evidence_type=evidence_type,
        analysis_track=track,
        physical_quantities=quantities,
        target_column_names=columns,
        target_column_ids=target_ids,
        result_type=result_type,
    )


def render_general_eda(data, pid, did):
    st.header("General EDA")
    if not data:
        st.info("Dataset을 먼저 등록하세요.")
        return
    frame = current_frame(data)
    columns = st.multiselect("분석할 컬럼", list(frame.columns), default=list(frame.select_dtypes(include="number").columns[:5]))
    tabs = st.tabs(["단변량", "변수 관계", "그룹 분석"])
    with tabs[0]:
        if st.button("단변량 계산", type="primary", key="exp001_univariate"):
            if not columns:
                st.warning("분석할 컬럼을 선택하세요.")
            else:
                result = univariate(frame, columns)
                st.json(result)
                profile = data.get("profile") or {}
                evidence = _create_ui_evidence(
                    data, did, "EDA-UNIVARIATE", "descriptive_statistics",
                    columns, [], result, {"columns": columns},
                    "univariate_statistics",
                )
                if evidence:
                    _store_evidence(data, evidence)
                    st.caption("Evidence ID: " + evidence["evidence_id"])
    with tabs[1]:
        if st.button("상관관계 계산", key="exp001_relationship"):
            if len(columns) < 2:
                st.warning("두 개 이상의 컬럼을 선택하세요.")
            else:
                result = relationship_analysis(frame, columns)
                st.json(result)
                evidence = _create_ui_evidence(
                    data, did, "EDA-RELATIONSHIP", "relationship",
                    columns, [], result, {"columns": columns},
                    "pairwise_relationship",
                )
                if evidence:
                    _store_evidence(data, evidence)
                    st.caption("Evidence ID: " + evidence["evidence_id"])
    with tabs[2]:
        numeric_columns = list(frame.select_dtypes(include="number").columns)
        if not numeric_columns:
            st.info("그룹 분석용 수치 컬럼이 없습니다.")
        else:
            numeric = st.selectbox("수치 컬럼", numeric_columns, key="exp001_group_numeric")
            group = st.selectbox("그룹 컬럼", list(frame.columns), key="exp001_group_column")
            if st.button("그룹 기술통계", key="exp001_group"):
                result = group_statistics(frame, numeric, group)
                st.json(result)
                evidence = _create_ui_evidence(
                    data, did, "EDA-GROUP", "group_statistics",
                    [numeric, group], [], result,
                    {"numeric_column": numeric, "group_column": group},
                    "group_statistics",
                )
                if evidence:
                    _store_evidence(data, evidence)
                    st.caption("Evidence ID: " + evidence["evidence_id"])


def render_physical_features(data, did=None):
    st.header("Physical Features")
    if not data:
        st.info("Dataset을 먼저 등록하세요.")
        return
    frame = current_frame(data)
    numeric_columns = list(frame.select_dtypes(include="number").columns)
    feature_type = st.selectbox("파생변수 관계식", ["회전동력", "온도차", "회전 기본주파수"])
    try:
        if feature_type == "회전동력":
            rpm = st.selectbox("회전속도 컬럼", numeric_columns)
            torque = st.selectbox("토크 컬럼", numeric_columns)
            rpm_unit = st.selectbox("회전속도 단위", ["rpm", "rad/s"])
            torque_unit = st.selectbox("토크 단위", ["Nm"])
            if st.button("Mechanical Power 계산", type="primary"):
                result = mechanical_power(frame[rpm], frame[torque], rpm_unit, torque_unit)
                st.dataframe(result.to_frame(), alt="Mechanical power result")
                if data:
                    evidence = _create_ui_evidence(
                        data, did or "", "PHYSICAL-MECHANICAL-POWER", "mechanical_power",
                        [rpm, torque], ["mechanical_power", "rotational_speed", "torque"],
                        {"count": int(result.notna().sum()), "mean": float(result.mean()),
                         "median": float(result.median()), "min": float(result.min()),
                         "max": float(result.max())},
                        {"formula": "P=2*pi*N*T/60", "rpm_unit": rpm_unit, "torque_unit": torque_unit},
                        "physical_derived_feature",
                    )
                    if evidence:
                        _store_evidence(data, evidence)
                        st.caption("Evidence ID: " + evidence["evidence_id"])
        elif feature_type == "온도차":
            temperature_2 = st.selectbox("기준 온도 컬럼 T2", numeric_columns)
            temperature_1 = st.selectbox("대상 온도 컬럼 T1", numeric_columns)
            unit_2 = st.selectbox("T2 단위", ["K", "degC", "degF"])
            unit_1 = st.selectbox("T1 단위", ["K", "degC", "degF"])
            if st.button("Temperature Difference 계산", type="primary"):
                result = temperature_difference(frame[temperature_2], frame[temperature_1], unit_2, unit_1)
                st.dataframe(result.to_frame(), alt="Temperature difference result")
                if data:
                    evidence = _create_ui_evidence(
                        data, did or "", "PHYSICAL-TEMPERATURE-DIFF", "temperature_difference",
                        [temperature_2, temperature_1], ["temperature"],
                        {"count": int(result.notna().sum()), "mean": float(result.mean()),
                         "median": float(result.median()), "min": float(result.min()),
                         "max": float(result.max())},
                        {"formula": "T2-T1", "units": unit_2 + "-" + unit_1},
                        "physical_derived_feature",
                    )
                    if evidence:
                        _store_evidence(data, evidence)
                        st.caption("Evidence ID: " + evidence["evidence_id"])
        else:
            rpm = st.selectbox("회전속도 컬럼", numeric_columns)
            rpm_unit = st.selectbox("회전속도 단위", ["rpm", "rad/s"])
            if st.button("Shaft Frequency 계산", type="primary"):
                result = shaft_frequency(frame[rpm], rpm_unit)
                st.dataframe(result.to_frame(), alt="Shaft frequency result")
                if data:
                    evidence = _create_ui_evidence(
                        data, did or "", "PHYSICAL-SHAFT-FREQUENCY", "shaft_frequency",
                        [rpm], ["rotational_speed", "shaft_frequency"],
                        {"count": int(result.notna().sum()), "mean": float(result.mean()),
                         "median": float(result.median()), "min": float(result.min()),
                         "max": float(result.max())},
                        {"formula": "rpm/60", "rpm_unit": rpm_unit},
                        "physical_derived_feature",
                    )
                    if evidence:
                        _store_evidence(data, evidence)
                        st.caption("Evidence ID: " + evidence["evidence_id"])
    except ValueError as exc:
        st.error(str(exc))


def render_routing(data, purpose, did=None):
    st.header("Deep Analysis Routing")
    if not data:
        st.info("Dataset을 먼저 등록하세요.")
        return
    profile = data.get("profile")
    if not profile:
        st.info("최신 Data Audit를 먼저 실행하세요.")
        return
    registry = load_registry()
    expert_mode = st.checkbox("전문가 수동 검토 모드", value=False)
    if expert_mode:
        selected_ids = st.multiselect(
            "검토 방법",
            ["D06", "D07", "S14", "S15", "V04", "V06", "Q02"],
            default=["D06", "D07", "S14", "V06"],
        )
    else:
        selected_ids = None
    methods = {method["id"]: method for method in registry["methods"]}
    conditions = audit_conditions(profile)
    conditions["goal"] = purpose
    conditions["dataset_id"] = did
    conditions["source_sha256"] = profile.get("source_sha256") or data.get("metadata", {}).get("sha256")
    conditions["dataset_version"] = profile.get("workspace_identity", {}).get("data_version", 0)
    conditions["attribute_profile_version"] = profile.get("attribute_profile", {}).get("version", 0)
    conditions.setdefault("raw_waveform", "UNKNOWN")
    conditions.setdefault("sensor_fs", "UNKNOWN")
    evidence_ids = [item["evidence_id"] for item in data.get("evidence_registry", [])]
    auto_discovery = discover_methods(
        profile=profile,
        conditions=conditions,
        evidence=data.get("evidence_registry", []),
        goal=purpose,
        data_structure=profile.get("data_structure", {}).get("kind"),
        analysis_track="both",
    )
    with st.expander("전체 Registry 자동 후보 탐색", expanded=True):
        st.metric("평가한 Registry 방법 수", auto_discovery["registry_method_count"])
        st.metric("발견 후보 수", auto_discovery["candidate_count"])
        st.json(auto_discovery["candidates"])
        if st.checkbox("Registry 후보 제외 근거 표시", key="exp001_discovery_excluded"):
            st.json(auto_discovery["excluded"])
        evidence_matching = match_evidence_to_methods(
            data.get("evidence_registry", []),
            registry=registry,
            conditions=conditions,
        )
        st.json(evidence_matching)
    evidence_by_method = {
        item["method_id"]: [
            evidence_item for evidence_item in data.get("evidence_registry", [])
            if evidence_item["evidence_id"] in item["supporting_evidence"]
        ]
        for item in evidence_matching["matches"]
    }
    if expert_mode:
        route_ids = selected_ids
    else:
        route_ids = [
            item["method_id"] for item in auto_discovery["candidates"]
            if item["discovery_status"] != "NOT_APPLICABLE"
        ]
    routes = build_routes(
        [methods[method_id] for method_id in route_ids if method_id in methods],
        conditions,
        evidence_by_method,
    )
    for route in routes:
        with st.expander(f"{route['priority']}. {route['route_name']} — {route['decision_status']}"):
            st.write("대상 컬럼:", route["target_columns"] or "미확인")
            st.write("지원 Evidence:", route["supporting_evidence"] or "없음")
            st.write("충족 조건:", route["decision"]["passed_conditions"])
            st.write("미충족 조건:", route["blocking_conditions"])
            st.write("미확인 조건:", route["missing_information"])
            st.write("제한사항:", route["limitations"])
            st.write("다음 행동:", route["next_action"])
    st.subheader("Evidence JSON")
    st.json(data.get("evidence_registry", []))
    st.subheader("전체 Decision Trace")
    st.json(routes)
