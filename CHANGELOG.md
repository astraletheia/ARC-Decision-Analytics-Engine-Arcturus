# ARC Changelog

새 버전 계보는 0.0.1부터 시작한다. 이전 V1/V2 내역은 [레거시 체인지로그](legacy/alt_history/root_documents/CHANGELOG.md)에 보존하며 ARC 릴리스 목록에 포함하지 않는다.

## [0.2.0] — Stable Intelligence Core Foundation

### 2026-11-29 — 전체 시스템 버전 확정

- 0.2.0은 ARC의 Intelligence Core Foundation 릴리스로 명명한다.
- 전체 Knowledge Registry 기반 Method Discovery를 확정한다.
- Evidence Matching, Aggregate Decision, Dynamic Routing과 독립 수치 검증을 통합한다.
- Engine First, Validation Driven을 공식 개발 전략으로 유지한다.
- 신규 GUI 고도화는 HOLD로 전환한다.
- `practice_data/`는 본격 실증용 LAW 원시 데이터로만 보존하며 수정하거나 Git 추적하지 않는다.

## [0.1.3-dev] — Development

### 다음 개발 단계

- 독립 엔진 및 CLI 실행 체계
- KAMP 저속 시계열 실증
- Evidence 무결성 경계조건 검증
- 공학 지식 기반 전문가 추론
- 추천 정확도·재현율 및 LLM 대비 성능 측정

## [0.1.2] — Stable Development Release

### 2026-11-29 — Intelligence Core Foundation 확정

- 전체 Knowledge Registry 대상 Method Discovery와 Evidence Matching을 제공한다.
- 복합 규칙의 Aggregate/Leaf 상태를 분리해 Decision Status를 정확히 계산한다.
- 모든 Evidence Track에서 Dataset·SHA-256·버전·Target Column ID를 검증한다.
- Blind와 Label-assisted Routing 산출물을 분리한다.
- 독립 수치 검증의 누락·불일치 실패 처리를 확정한다.
- AUDIT-001, AUDIT-002, AUDIT-003의 수정 전 산출물과 수정 후 산출물을 보존한다.
- 다음 단계 v0.1.3은 Engine Independence & KAMP Engineering Validation으로 이관한다.

## [0.1.2-dev] — 개발 중

### 2026-11-29 — Intelligence Core Foundation

- 전체 180개 Knowledge Registry Method를 대상으로 하는 Method Discovery를 추가했다.
- Evidence Type과 물리량을 기반으로 한 Evidence Matching 초안을 추가했다.
- NOT_APPLICABLE 판단과 구체적인 Next Action 생성을 개선했다.
- Blind와 Label-assisted Evidence 및 조건 격리 검사를 추가했다.
- 독립 기준값과 ARC Evidence의 허용 오차 비교 및 실패 종료 코드 기능을 추가했다.
- 최소 회전동력·온도차·회전 주파수·FFT 전제 공학 지식 계약을 추가했다.

## [0.1.1] — 개발 중 / Unreleased

### 2026-11-29 — ARC-EXP-001 판정 보정

- Audit 결측 사실을 D06의 `missing_checked` 조건으로 전달했다.
- D07을 정적 운전영역 분석과 시간 변화점 분석으로 분리했다.
- 회전동력 분포, 온도차, 정상·고장 기술 비교, 속도·토크 운전영역을 검증했다.
- 실제 Evidence JSON과 전체 Decision Trace를 생성했다.
- Blind Track의 라벨·식별자 격리와 공개 고장 규칙 비사용을 검증했다.

## [0.0.1] — 개발 중 / Unreleased

### 2026-11-29 — EXP-001 초기 파이프라인

- General EDA, Physical Features, Evidence, Decision, Deep Routing 초안을 구현했다.
- AI4I 독립 기준 분석 문서와 ARC-EXP-001 작업 계획을 추가했다.
- 전문가 시스템 모듈과 원본 마크다운 보존문서가 포함되어 있다.
- 전체 127개 회귀 검증과 AI4I 직접 EDA 검증을 수행했다.

## [0.0.1] — 개발 중 / Unreleased

### 2026-11-29 — 프로젝트 재정립

- 프로젝트를 ARC(아크투러스), Analysis Routing Core, 분석 경로 결정 엔진으로 변경했다.
- 프로젝트 폴더·진입점을 ARC/ARC.py로 변경하고 화면·보고서·HTML 내보내기·AI 명세 파일 이름과 환경 변수를 통일했다.
- VERSION을 0.0.1으로 설정했다. 정식 출시·전체 검증 완료 표시는 하지 않는다.
- 선행 버전 소스·문서·검증·편집기 복구 기록을 legacy/alt_history/로 이관하고 소스 사본의 SHA-256을 기록했다.
- 프로젝트 정의·로드맵·제약·구조·실행 안내·검증 기준을 새 계보에 맞게 재작성했다.
- 기존 감사·매핑·자동 감사·규칙 Registry는 선행 기반으로 유지했다. 실제 데이터와 과거 프로젝트 결과 및 Git 이력은 보존했다.

### 남은 릴리스 목표

핵심 EDA의 표준 근거 출력, 근거 기반 분석 우선순위 추천, 수동 대비 KPI 실증은 [로드맵](ROADMAP.md)과 [현재 상태](docs/STATUS.md)에서 추적한다. 이번 재정립은 이 기능들의 구현 완료를 의미하지 않는다.

### 2026-11-29 — Data Inspection & Attribute Management

- Data Inspection 작업 공간과 읽기 전용 필터/정렬/검색/위치 연결·CSV/원본 위치 추출을 추가했다.
- Attribute Profile 1.0, 속성별 claim·출처·확인 상태·충돌·UNKNOWN·문서 검토·일괄 편집·Undo를 추가했다.
- 외부 AI용 양식/Schema/프롬프트·Import 검증/Preview/승인/Export를 추가했다. 새로운 내부 LLM API는 추가하지 않았다.
- Raw/Working/View/Derived를 분리하고 승인 전처리·전후 통계·데이터 Undo/복원·이력·프로젝트 복원을 구현했다.
- 데이터/속성 버전과 stale 방지, 삭제 후 구간 재검사, 역할별 검사·Feature 구분, 확인된 속성의 기존 조건 브리지를 개선했다.
- 배경 #101216, 강조 #D5B77E를 적용했다. 원본·Registry·이전 소스·Git 이력·버전 0.0.1을 유지했다.
- 실제 검증 결과와 한계는 docs/VALIDATION.md에 기록한다. P1·본격 EDA/Routing·KPI는 후속 범위다.

### 2026-11-29 — ARC-EXP-001 기준 분석 기반

- General EDA를 단변량·관계·그룹 기술통계 모듈로 분리하고 합성 테스트를 추가했다.
- 회전동력, 온도차, 회전 기본주파수를 단위 검증 기반 파생변수로 구현했다.
- Evidence, Decision, Deep Route 초안을 추가하고 Streamlit의 최소 화면을 연동했다.
- AI4I 독립 기준 분석과 EXP-001 작업 계획을 `docs/experiments/ARC-EXP-001/`에 기록했다.
- 이 변경은 전체 릴리스 또는 추천 품질 검증 완료를 의미하지 않는다.
