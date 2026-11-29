# ARC Development Log

## 2026-11-29 — v0.2.0 Engineering Intelligence 확정

전체 시스템 버전을 0.2.0으로 확정하고 로드맵의 v0.2.x 목표를 코드명과 개발 순서로 정리했다.

`practice_data/`는 본격 실증용 LAW 원시 데이터로 지정했다. AI4I 및 KAMP 원시 CSV는 이번 릴리스에서 수정하거나 Git 추적하지 않았다. 다음 실증은 LAW 데이터의 원시 파이프라인에서 시작한다.

## 2026-11-29 — v0.1.2 Release Finalization

버전을 0.1.2로 확정하고 Engine First, Validation Driven 개발 전략을 문서에 반영했다. AUDIT-001~003의 수정 전 산출물과 수정 후 산출물은 별도 보존한다.

최종 검증은 Python 151개와 JavaScript 엔진 자체 점검, AI4I 독립 수치 10개 지표를 대상으로 수행한다. 전체 Approved Working Dataset Blind 재실행 등 미완료 항목은 v0.1.3로 이관한다.

## 2026-11-29 — v0.1.2 Release Finalization

`release/0.1.2`의 AUDIT-001~003 수정사항을 최종 검증하고 버전을 0.1.2로 확정했다. Aggregate 및 Leaf 규칙 상태를 분리해 복합 규칙의 최종 Decision Status를 정확히 계산하며, 모든 Evidence Track의 식별자와 대상 컬럼을 검증한다.

Engine First, Validation Driven을 공식 개발 전략으로 반영했다. Streamlit은 보조 검토 인터페이스로 유지하고 신규 GUI 고도화는 HOLD한다.

검증 통과 결과는 Python 151개, JavaScript 엔진 자체 점검, AI4I 독립 수치 10개 지표이다. 전체 Working Dataset Blind 재실행, KAMP 저속 시계열 실증, 독립 CLI 체계, 추천 정확도, LLM 비교는 v0.1.3 이후로 이관한다.

## 2026-11-29 — v0.1.2-dev Intelligence Core Foundation

`release/0.1.2`에서 기존 180개 Knowledge Registry를 기준으로 Method Discovery와 Evidence Matching을 구현했다. 새로운 결과는 별도 엔진 복제 없이 `core/intelligence_core.py`가 Decision/Evidence 계약을 재사용한다.

Blind Context는 라벨 값·정상/고장 건수·라벨 기반 Evidence를 분리하고, 독립 검증 스크립트는 ARC와 Reference 값을 절대/ 상대 허용 오차로 비교해 불일치 시 종료 코드 2로 실패한다. 구체적인 Next Action과 D06/D07 회귀를 유지했다.

실행 산출물은 [v0.1.2 결과](experiments/ARC-EXP-001/v0.1.2/RESULT.md), [검증 보고서](experiments/ARC-EXP-001/v0.1.2/TEST_REPORT.md), [독립 검증](experiments/ARC-EXP-001/v0.1.2/REFERENCE_VERIFICATION.json)에 기록했다.

## 2026-11-29 — ARC-EXP-001 판정 보정

Audit에서 직접 계산된 결측 사실이 `missing_checked` 조건으로 전달되도록 수정했다. D06은 숫자형과 결측 검사 완료를 충족하면 RECOMMENDED가 되며, 라벨 의미·신뢰성은 별도 확인 상태로 남는다.

D07은 NO로 확인된 비시간축 자료에서 정적 운전영역/군집분석을 허용하고, Timestamp가 UNKNOWN/YES인 시간 변화점 분기는 계속 별도 검토한다. 회전동력, 온도차, 정상·고장 효과 크기 초안, 속도·토크 운전영역, 제품 유형별 그룹 통계, Blind Track 범위 검사를 추가했다.

실제 Evidence와 Decision Trace는 [actual_exp001_evidence.json](experiments/ARC-EXP-001/actual_exp001_evidence.json)에, 독립 수치 기준은 [exp001-independent-reference.json](validation/exp001-independent-reference.json)에 저장했다. 전체 Python 회귀 131개와 2026-11-29 실제 AI4I 실행을 검증했으며 P-value, 관측 독립성, 물리적 고장 원인은 미검증으로 명시한다.

## 2026-11-29 — v0.0.1 계보 재정립

사용자 요청에 따라 외부 프로젝트 정의서를 읽고 새 프로젝트 정체성을 ARC(아크투러스), Analysis Routing Core로 정했다. 정의서의 계획은 개발 기준으로 반영하고 모든 기능의 즉시 구현·릴리스·외부 공개 지시로 해석하지 않았다.

재정립 직전 소스·설정·문서 82개를 해시와 함께 보존했다. 기존 archive와 문서·과거 버전 전용 검증 스크립트를 legacy/alt_history/로 이관했다. 원문 정의서는 바이트 그대로 보존했다. 제조 원본·과거 프로젝트 결과·Git 이력은 변경하지 않았다.

폴더/진입점·화면·보고서·JS 연결·AI 설정 이름·현재 문서를 ARC 기준으로 정리했다. VERSION은 0.0.1이며 개발 중으로 표시한다. 선행 Registry와 감사 계산은 재사용한다. 전처리·핵심 EDA 표준화·근거 기반 추천·KPI 실증은 미완료 목표로 남긴다. 검증 결과는 [VALIDATION](VALIDATION.md)에 별도로 기록한다.

Python 72개, JavaScript 자체 점검 12개와 추가 단언, 실제 CSV 5개, 새 경로의 Streamlit 런타임 및 HTML 내보내기 검증을 통과했다. 원본 CSV·정의서와 지식 Registry를 보존했다. 사용자용 서버는 ARC.py 진입점으로 재시작하며 테스트용 agent API 서버는 검증 후 종료한다.

## 2026-11-29 — Data Inspection & Attribute Management 구현 보고

### 개발 전 감사

Streamlit 진입점 ARC.py/app.dashboard, 기존 CSV loader/registration, automatic_audit의 signature·수치/의미 재사용, Data Manager 역할 편집과 AI Index를 조사했다. 프로젝트 저장은 metadata/profile 중심이며 승인 Working/Undo/통합 Attribute는 없었다. 지식 Registry 180 methods/259 conditions와 legacy JS 엔진·core.audit_bridge, 기존 72개 Python 회귀 및 AI4I/KAMP 검증을 확인했다. 기존 수치 audit 함수는 재작성하지 않고 확장 계층을 연결했다. 작업 전 현재 소스/문서/설정 73개와 요청 원문을 legacy/arc_history/before_inspection/에 SHA-256과 함께 보존했다.

### 구현 결과

조회 범위·컬럼·정렬·검색·수치/범주/라벨 필터·AND/OR·결과 비율·선택 행·CSV와 위치 추출, 8종 주요 품질 후보의 원본 위치 연결을 구현했다. 시간 파싱/역전/중복·ID 반복·희소 범주·라벨 불균형 검사도 상태별로 보고한다. 수치 미확인 변수는 제한 기술통계에 포함하면서 확정 Feature와 구분했다.

Dataset/Column/Signal/Label 속성·사용자 정의·복수 컬럼·UNKNOWN·출처/근거·확인 상태·충돌·문서 검토·외부 Profile을 구현했다. Import는 데이터셋/해시/버전/컬럼/타입/단위를 검증하고 Preview 승인 후 적용한다. 외부의 검증 주장을 자동 신뢰하지 않으며 새 상충 근거가 들어오면 해결했던 충돌도 다시 연다.

Raw/Working/View/Derived, 승인 전처리, 단위와 별도 범위/규격/관리 한계 변환, Timestamp 단위 연동, 전후 통계, 작업/속성 이력, Undo/원본 복원, 저장/재실행 복원, 데이터셋 격리, 버전별 감사 및 오래된 EDA/Decision 무효화를 구현했다. 삭제 후 원본 위치 단절을 시간 구간 경계로 재검사하며 보간하지 않는다.

### 생성·수정 파일

| 구분 | 경로 |
|---|---|
| 신규 데이터 계층 | data_engine/workspace.py, inspection.py, preprocessing.py |
| 신규 속성 계약 | core/attributes.py, docs/attribute_profile.schema.json |
| 신규 UI | app/inspection_workspace.py |
| 기존 기능 연동 | data_engine/schema.py, semantics.py, automatic_audit.py; core/project_manager.py, index_interpretation.py, audit_bridge.py; app/dashboard.py, audit_view.py, semantic_controls.py, reports.py |
| 신규 검증 | tests/test_inspection.py, test_inspection_ui.py, validate_inspection.py; tools/verify_inspection_runtime.py |
| 디자인 | .streamlit/config.toml |
| 문서 | README·CHANGELOG·ROADMAP·PROJECT_DEFINITION·STATUS·ARCHITECTURE·AI_INDEX·DEVELOPMENT_LOG·VALIDATION·DECISIONS·FILE_MANAGEMENT·data_engine README·AGENTS |

### 검증 결과

Python 115개 전체 회귀, JavaScript 자체 점검 12개 및 추가 단언, 실제 AI4I/KAMP 5개, Synthetic/Profile/무결성/프로젝트 복원, 실제 Streamlit 6개 작업 화면과 Preview→승인→적용→Undo를 실행해 통과했다. 기존 감사 화면과 새 속성/단위의 동기화, 라벨 의미 UNKNOWN 시 신뢰 철회, 보조 라벨→이진 센서 재분류도 검증했다. 상세 값과 재현 명령은 VALIDATION.md를 따른다. 신규 실제 런타임 예외·경고는 없었다. 브라우저 픽셀 배치 검사는 미실행이다.

### 미구현 및 사유

P1의 물리 허용범위/MAD/포화·복제 컬럼·다중 CSV 비교/병합은 필수 P0 이후로 보류했다. 본격 General EDA·표준 Evidence 산출·근거 기반 추천 우선순위, 전문 지식 검색, 고급 DSP/SPC·ML·분산 처리·내부 API 신규 연동은 요청의 HOLD/후속 범위다. KPI 시간 절감·추천 정확도·실제 고장 원인과 외부 AI 의미 정확도는 측정/검증하지 않았다. Undo 개수와 CSV/메모리 한계, 원본 미보관 시 Raw 재연결 필요를 명시했다.

### 후속 준비

analysis_contract는 데이터/속성 버전·행/컬럼 ID·Feature 집합·검사·관측 구조·Attribute Profile·Evidence/Decision 필드 계약을 제공한다. 현재 Audit와 검토된 공통 센서 사실은 기존 조건 브리지에 전달한다. Knowledge Registry의 내용을 바꾸지 않았다. 완전한 Evidence Registry 및 Decision History UI·추천 엔진 확장은 이 계약을 기준으로 이어간다. 버전은 0.0.1을 유지하며 릴리스·원격 Push·Git 이력 삭제를 하지 않았다.

## 2026-11-29 — ARC-EXP-001 TASK 001~초기 구현

기존 저장소 감사 결과는 Data Inspection/Attribute/Preparation과 119개 기본 회귀를 재사용 가능한 기반으로 확인했다. Streamlit 환경의 전체 회귀는 EXP-001 모듈 추가 후 127개 모두 통과했다.

AI4I 로컬 CSV의 독립 기준 분석을 수행해 10,000행·14컬럼·결측 0·중복 0을 확인했다. 목표 라벨 339건과 보조 라벨 분포를 별도 기록했으며, 기존 감사 결과나 공개 고장 규칙을 정답으로 사용하지 않았다.

새로 구현한 범위는 `data_engine/eda.py`의 단변량·관계·그룹 기술통계, `engineering/features.py`의 회전동력·온도차·회전 기본주파수, `core/evidence.py`의 Evidence/Stale 계약, `core/decision.py`와 `core/routing.py`의 규칙 초안이다. Streamlit에는 General EDA, Physical Features, Analysis Evidence, Deep Routing 최소 화면을 추가했다.

현재 미검증 범위는 독립 Reference의 AI4I 실제 화면 실행, 사용자 검토 기반 추천 적합성, 실데이터 피처의 자동 속성 대응, Evidence 영속화 완전 검증, KAMP 범용성, KPI 측정이다. 이 범위가 검증되기 전 추천 품질을 성공으로 보고하지 않는다.

### 2026-11-29 — AI4I 실제 데이터 투입 결론

AI4I 10,000×14 CSV를 ARC `register_csv`와 `ensure_audit`로 직접 등록했다. 원본 SHA-256은 `dc6630cd9b1f0f853922fad78a1b6436570d3f1ec863f1dd5c4340ac56bc8a8e`이며 결측과 중복은 0이었다.

Track A에서는 목표 라벨 9661 정상·339 고장과 보조 라벨 불일치 27건을 보존했다. 고장 행은 평균 회전속도 1496.49 rpm, 평균 토크 50.17 Nm, 평균 공구마모 143.78 min을 보였다. Track B에서는 목표·보조 라벨을 모두 일반 Feature에서 제외했다.

계산된 주요 관계는 회전속도-토크 Pearson -0.875027, Spearman -0.916474 및 대기-공정 온도 Pearson 0.876107, Spearman 0.864217였다. Mechanical Power는 평균 6279.745 W, 온도차는 평균 10.001 K, 회전 기본주파수는 평균 25.646 Hz였다.

D07 운전 Regime, V06 OMA, S14 필터 경로는 실제 시간축·원파형·센서 취득주파수 미확인으로 차단하거나 보류했다. 프로젝트 재복원에서 원본 CSV, Profile과 3 Evidence가 유지됨을 확인했다.
