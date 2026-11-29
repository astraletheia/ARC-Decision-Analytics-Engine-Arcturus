# ARC Knowledge Registry

registry.json은 선행 프로토타입에서 계승한 지식 자산이며 source_info.json에 원본 해시·규모가 기록되어 있다. rule_overrides.json은 적용 조건 보정이다. 재정립 과정에서 이 세 파일의 내용은 변경하지 않는다.

Registry 내부 버전과 인용 속 명칭은 역사적 출처이며 앱 버전 0.1.0과 다르다. 현재 조건 기반 후보 출력은 EDA 근거 기반 우선순위 추천의 완성을 뜻하지 않는다. 이론·임계값·적용 전제의 독립 검증과 표준 근거 연계는 로드맵에 따라 수행한다.

## 전문가 시스템 모듈

`expert_modules.json`은 과거 마크다운에서 이식한 두 전문가 지식 모듈을 구조화한 데이터다.

- `rotating_fault_diagnosis`: 회전기계 결함 후보, 메커니즘, 발생 원인, 검증 방법, 지문 예시
- `modal_analysis_checklist`: FEM/EMA/OMA 적용 조건과 모드해석 샘플링 판정

`expert_system.py`는 데이터에 대한 순수 판정·계산 함수를 제공한다. Streamlit 화면은 `app/expert_system.py`에 있으며 계산 알고리즘을 포함하지 않는다.

두 모듈의 기존 진단 문구와 주파수 지문은 후보 검토 근거이며 제조 공정의 확정 결함 판정 또는 미지 원인을 구성하지 않는다. 절대 진폭 임계값은 정의하지 않는다.
