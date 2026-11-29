import streamlit as st

from knowledge.expert_system import (
    assess_sampling,
    evaluate_modal_analysis,
    get_expert_module,
    rotating_frequency_markers,
)


def _render_rotating_module():
    module = get_expert_module("rotating_fault_diagnosis")
    group_by_id = {group["id"]: group["name"] for group in module["groups"]}

    c1, c2 = st.columns([1, 2])
    with c1:
        group_names = ["전체"] + [group["name"] for group in module["groups"]]
        selected_group = st.selectbox("결함 그룹", group_names)
        choices = module["faults"]
        if selected_group != "전체":
            choices = [fault for fault in choices if group_by_id[fault["group"]] == selected_group]
        fault_name = st.selectbox("결함 후보", [fault["name"] for fault in choices])
    fault = next(fault for fault in choices if fault["name"] == fault_name)

    with c2:
        st.subheader(f"{fault['name']} / {fault['englishName']}")
        st.caption(f"분류: {group_by_id[fault['group']]}")
        st.write("**메커니즘**")
        st.write(fault["mechanism"])
        st.write("**발생 원인**")
        st.write(fault["causes"])
        st.write("**검증 방법**")
        st.write(fault["verification"])
        signature = fault["signature"]
        if signature:
            st.write("**검토 지문 예시**")
            st.json(signature)

    st.divider()
    st.subheader("회전 주파수 계산기")
    rpm = st.number_input("회전속도 (RPM)", min_value=0.0, value=1740.0, step=10.0)
    line_frequency = st.number_input("전원 주파수 (Hz)", min_value=0.0, value=60.0, step=1.0)
    poles = st.number_input("전동기 극수", min_value=2, value=4, step=2)
    teeth = st.number_input("기어 잇수", min_value=0, value=20, step=1)
    blades = st.number_input("날개 수", min_value=0, value=5, step=1)
    with st.expander("베어링 치수 및 접촉각"):
        ball_count = st.number_input("볼 수", min_value=0, value=8, step=1)
        ball_diameter = st.number_input("볼 직경 d (mm)", min_value=0.0, value=8.0)
        bearing_diameter = st.number_input("베어링 피치직경 D (mm)", min_value=0.0, value=40.0)
        contact_angle = st.number_input("접촉각 (deg)", min_value=0.0, value=0.0)
    if st.button("주파수 지문 계산"):
        markers = rotating_frequency_markers(
            rpm,
            teeth=teeth or None,
            blades=blades or None,
            ball_count=ball_count or None,
            ball_diameter=ball_diameter or None,
            bearing_diameter=bearing_diameter or None,
            contact_angle_deg=contact_angle,
            line_frequency=line_frequency or None,
            poles=poles or None,
        )
        st.json(markers)
        st.caption("계산값은 후보 검토 지문이며 실제 결함 판정이나 절대 진폭 기준이 아닙니다.")


def _render_modal_module():
    module = get_expert_module("modal_analysis_checklist")
    states = st.session_state.setdefault("expert_modal_states", {})
    for group in module["groups"]:
        with st.expander(group["name"], expanded=True):
            for item in group["items"]:
                states[item["id"]] = st.segmented_control(
                    item["name"],
                    options=["unknown", "yes", "no"],
                    format_func=lambda value: {"unknown":"미확인","yes":"충족","no":"미충족"}[value],
                    key=f"expert_modal_{item['id']}",
                    default=states.get(item["id"], "unknown"),
                )
                st.caption(item["criteria"])

    if "sampling" in states:
        st.divider()
        st.subheader("샘플링 주파수 적절성")
        fmax = st.number_input("목표 최대 주파수 (Hz)", min_value=0.0, value=100.0)
        fs = st.number_input("실제 샘플링 주파수 (Hz)", min_value=0.0, value=10.0)
        if st.button("샘플링 판정"):
            try:
                result = assess_sampling(fmax, fs)
            except ValueError as exc:
                st.error(str(exc))
            else:
                st.metric("나이퀴스트 주파수", f"{result['nyquist_hz']:.3f} Hz")
                st.metric("샘플링 배율", f"{result['ratio']:.3f}배")
                st.write(result["status"])
                st.caption("센서 대역폭과 Anti-aliasing Filter는 별도 확인이 필요합니다.")

    st.divider()
    st.subheader("최종 적용 가능성")
    for method_id, result in evaluate_modal_analysis(states).items():
        c1, c2 = st.columns([1, 3])
        c1.metric(method_id, f"{round(result['ratio'] * 100)}%")
        c2.write(f"**{result['name']} — {result['status']}**")
        if result["failed"]:
            st.error("미충족: " + ", ".join(result["failed"]))
        if result["unknown"]:
            st.info("미확인: " + ", ".join(result["unknown"]))
    if st.button("모든 모드해석 조건 초기화"):
        st.session_state.pop("expert_modal_states", None)
        for group in module["groups"]:
            for item in group["items"]:
                st.session_state.pop(f"expert_modal_{item['id']}", None)
        st.rerun()


def render():
    st.header("Expert Systems")
    st.caption("이전 마크다운 전문가 모듈을 구조화한 지식 화면입니다. 결과는 확인 지침이며 단독 결론으로 사용하지 않습니다.")
    tab_rotating, tab_modal = st.tabs(["회전기계 원인진단", "모드해석 체크리스트"])
    with tab_rotating:
        _render_rotating_module()
    with tab_modal:
        _render_modal_module()
