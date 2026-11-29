# ARC-EXP-001 Experiment Plan

## Scope

ARC-EXP-001는 AI4I 2020 Predictive Maintenance Dataset을 사용해 CSV 등록부터 심화분석 경로 추천까지 이어지는 공통 분석 파이프라인을 검증한다. 이 실험은 AI4I 전용 제품으로 개발하거나 공개 고장 규칙을 판단 엔진에 하드코딩하지 않는다.

## Execution Sequence

| Task | Status | Main Output |
|---|---|---|
| TASK 001 Existing System Audit | 완료 | 기존 기능 재사용 범위, 미구현 범위, 회귀 기준 |
| TASK 002 AI4I Reference Analysis | 진행 중 | 독립 기술통계, 관계 분석, Track A/B 분리 |
| TASK 003 General EDA | 예정 | 구조화된 단변량·관계·그룹 Evidence |
| TASK 004 Physical Feature Generation | 예정 | 회전동력, 온도차, 회전 기본주파수 |
| TASK 005 Evidence Integration | 예정 | 버전·출처·무효화 계약 |
| TASK 006 Decision Engine Integration | 예정 | 추천·조건부·차단·UNKNOWN 판정 |
| TASK 007 Deep Analysis Routing | 예정 | 우선순위 경로와 다음 행동 |
| TASK 008 End-to-End Validation | 예정 | Unit, Negative, Integration, Regression, 범용성 |

## TASK 001 Audit

- 기존 Python 회귀는 Streamlit 환경에서 119개 통과했다.
- 재사용 대상: `data_engine/audit.py`, `data_engine/semantics.py`, `core/attributes.py`, `core/audit_bridge.py`, `knowledge/registry.json`, 기존 JS 엔진.
- 기존 기술통계는 실수형 컬럼의 Count, Mean, Median, 표본/모집단 분산과 표준편차, Quantile, IQR, RMS, Peak-to-Peak, 왜도, 첨도를 이미 계산한다.
- 미구현 대상: 공통 Pearson/Spearman 관계 Evidence, 구조화된 그룹 효과, Physical Feature, Evidence Registry, Decision Trace, Routing.
- 기존 라벨과 레지스트리 자산은 보존하며 본 실험에서 추가를 위한 더미 결과를 만들지 않는다.

## AI4I Reference Track

### Track A — Label-assisted

- `Machine failure`과 보조 고장 라벨을 신뢰 상태로만 사용할 수 있다.
- 정상·고장 분포, 라벨 불일치, 물리변수 차이를 분석한다.
- 목표 라벨과 보조 라벨은 일반 입력 Feature에서 제외한다.

### Track B — Blind

- 목표 라벨과 보조 고장 라벨을 일반 입력 및 추천 근거에서 제외한다.
- 물리변수 분포, 극단값 후보, 온도·속도·토크 관계를 독립 분석한다.
- 공개 생성 규칙을 Blind 추천에 사용하지 않는다.

## Evidence and Isolation Rules

- 원본 CSV와 프로젝트 데이터를 변경하지 않는다.
- 컬럼명은 확인된 속성 기반으로 매핑하며 AI4I 전용 컬럼명을 판단 엔진에 하드코딩하지 않는다.
- 실제 시간축이 없으면 행 순서를 시간축으로 승격하지 않는다.
- 센서 취득 주파수, 라벨 신뢰성, 관측 단위가 UNKNOWN이면 해당 분석을 차단하거나 보류한다.
- 계산 성공과 물리 해석 검증을 분리한다.
- 모든 결과는 Dataset/Attribute/Data/Algorithm 버전을 포함한다.

## Initial Implementation Priority

1. 일반 수치 관계를 계산하는 `data_engine/eda.py`
2. 속성과 단위를 확인한 뒤 파생변수를 생성하는 `engineering/features.py`
3. EDA와 파생변수의 표준 저장 계약을 제공하는 `core/evidence.py`
4. 필수·권장·차단 조건을 평가하는 `core/decision.py`
5. 경로 순서와 다음 행동을 생성하는 `core/routing.py`
6. 기존 Streamlit 메뉴에 최소 화면 연동
7. Unit/Negative/Integration/실데이터 회귀 검증과 보고서 갱신
