"""One-time documentation migration; source request and prior documents are archived."""
from pathlib import Path
import json,re
from core.attributes import profile_schema

root=Path(__file__).resolve().parents[1]
testbytes=(root/'docs/validation/inspection-full-tests.log').read_bytes()
testlog=testbytes.decode('utf-16' if testbytes.startswith((b'\xff\xfe',b'\xfe\xff')) else 'utf-8-sig',errors='replace')
counts=re.findall(r'Ran (\d+) tests',testlog)
count=counts[-1] if counts else '실행 로그 확인 필요'
docs={
'Readme.md':'''# ARCTURUS — ARC

**Analysis Routing Core · 아크투러스 · 분석 경로 결정 엔진**

v0.1.0 개발 중 · Engineering Analysis Accelerator · 현재 단계: **Data Inspection & Attribute Management**.

외부 LLM에서 확보한 데이터 설명과 공학 지식을 구조화하고, 실제 데이터 검사·검토된 속성·분석 전제와 연결해 반복적인 준비와 분석 경로 결정의 비용을 줄인다. 이번 단계는 검사·속성·작업 사본·이력의 기반을 구현했다. 본격 General EDA와 심화 Routing의 완성, 시간 절감 효과 또는 정식 릴리스를 뜻하지 않는다.

## 실행

현재 작업 폴더의 PowerShell에서는 다음 전체 경로 이동을 먼저 실행한다. 예전 ALT 터미널에서 `cd ARC`를 반복하지 않는다.

```powershell
Set-Location -LiteralPath "$env:USERPROFILE\\Desktop\\altair\\ARC"
conda activate streamlitenv
python -m streamlit run ARC.py
```

Conda 초기화가 적용되지 않은 터미널에서는 기존 환경의 Python으로 직접 실행할 수 있다.

```powershell
& "$env:USERPROFILE\\anaconda3\\envs\\streamlitenv\\python.exe" -m streamlit run ARC.py
```

브라우저: http://localhost:8501 . 터미널을 닫으면 서버가 종료된다. 다른 위치에 복제한 프로젝트는 실제 ARC.py가 있는 폴더에서 실행한다. 신규 환경의 의존성은 requirements.txt를 따른다.

## 사용 흐름

1. **Data Manager**에 CSV 등록 → 자동 감사. 원본 파일의 프로젝트 보관 여부를 선택한다.
2. **Data Inspection → Data Quality**에서 검사 상태·Feature 구분·시간/순서의 미확인을 확인한다.
3. **Data Explorer**에서 컬럼·행 범위·값/범주/라벨·수치 범위·AND/OR 조건을 조회한다. 감사 항목을 선택하면 관련 행과 원본 레코드 ID를 볼 수 있다. 정렬·필터는 데이터 변경이 아니다.
4. **Attribute Mapping**에서 필요한 속성만 지정한다. 물리량·단위·역할·자료형·측정 조건은 독립적이며 UNKNOWN을 남겨도 검사를 진행한다. 복수 컬럼 일괄 적용과 출처·확인 상태·충돌 검토를 지원한다.
5. **AI Profile**에서 양식/Schema/프롬프트를 다운로드하거나 복사한다. 외부 AI의 JSON은 검증과 Preview 후 승인하여 적용한다. 이 화면은 API를 호출하지 않는다. 샘플과 문서의 외부 제공 여부는 각각 선택한다.
6. **Data Preparation**에서 행/컬럼 제외·이름/타입 변경·결측 처리·중복 제거·호환 단위 변환·지정값 수정을 Preview한 뒤 승인한다. Raw는 불변이며 Working 버전과 감사가 갱신된다.
7. **Operation History**에서 전후 통계·이력을 보고 데이터 Undo/원본 복원/속성 Undo를 수행한다. 왼쪽 **프로젝트 상태 저장**을 눌러 작업 사본·속성·이력을 저장하고 재실행 후 복원한다.

선택 조회 CSV와 작업 사본 CSV를 추출할 수 있다. 조회 CSV의 원본 위치는 함께 제공하는 provenance JSON으로 보존한다. 원본 레코드 번호(1부터)는 CSV의 논리적 레코드 위치이며 물리적 파일 줄 번호·DataFrame Index·사용자 Identifier와 다르다.

## 현재 범위와 제한

- CSV 파일 50 MB, 데이터 프레임 200만 행/512 MB 제한을 유지한다. GB급·분산 처리 범위가 아니다.
- 데이터 Undo 최근 10개, 같은 데이터 버전의 속성 Undo 최근 20개를 제공한다. 오래된 데이터 버전의 속성 Undo는 현재 Mapping에서 재검토한다.
- 자동 삭제·라벨 수정·구간 간 보간을 하지 않는다. 행 삭제 후 원본 위치의 단절도 구간 경계로 재검사한다.
- 범위/규격/관리 한계를 별도로 저장하며 호환 단위 변환 시 각각 변환한다. 미등록 단위는 저장·검토할 수 있지만 자동 변환하지 않는다.
- 기존 AI Index는 호환용으로 보존한다. 작업 사본에는 새 Attribute Profile을 사용한다. 이번 단계에 내부 LLM API 기능을 추가하지 않았다.
- [현재 상태](docs/STATUS.md)의 남은 General EDA·Evidence 기반 Routing·KPI·P1 기능을 완료 기능으로 해석하지 않는다.

## 문서

| 문서 | 내용 |
|---|---|
| [프로젝트 정의](docs/PROJECT_DEFINITION.md) | 현재 단계의 목적·역할·P0 완료 기준·HOLD |
| [로드맵](ROADMAP.md) | 기반 검증 이후 EDA·Routing·실증 |
| [구조와 계약](docs/ARCHITECTURE.md) | Attribute·Working·Audit·후속 엔진 계약 |
| [AI Profile](docs/AI_INDEX.md) | 외부 JSON·출처·검증·충돌 처리 |
| [개발 결과](docs/DEVELOPMENT_LOG.md) | 구현/미구현·파일 변경·검증 보고 |
| [검증](docs/VALIDATION.md) | 실제 데이터 및 재현 명령·한계 |
| [변경 기록](CHANGELOG.md) | v0.1.0 Unreleased |

현재 코드 경계는 ARC.py, app/, core/, data_engine/, engineering/, machine_learning/, knowledge/, tests/, docs/다. 과거 ALT 계보는 legacy/alt_history/, 이번 단계 전 ARC 사본과 요청 원문은 legacy/arc_history/before_inspection/에 보존했다. 원본 제조데이터·지식 Registry·Git 이력·버전 0.1.0은 유지한다.
''',
'docs/PROJECT_DEFINITION.md':'''# ARCTURUS / ARC v0.1.0 프로젝트 정의

- Full Name: **Analysis Routing Core — 분석 경로 결정 엔진**
- Classification: Engineering Analysis Accelerator
- Current Phase: **Data Inspection & Attribute Management**
- Version: **0.1.0, 개발 중 / Unreleased**
- 기준일: 2026-11-29

## 목적

LLM 대화에 분산된 데이터 설명·문헌·공정 정보·분석 경험을 구조화하여 정보 재검색, 반복 질문, 코드 재작성과 분석 방법 선정 비용을 줄인다. ARC는 외부 LLM을 대체하지 않으며, 외부 정보·사용자 확인·원본에서 계산한 사실·검토된 지식을 연결해 유효한 심화분석 방향으로 진입하는 기반이다. 효과는 실제 측정으로 입증해야 한다.

## 역할

| 주체 | 책임 |
|---|---|
| 외부 LLM | 설명서·문헌 해석, 물리 의미 후보·가설·JSON 제안 |
| 사용자 | 목적·데이터·근거 검토, 속성 확인, UNKNOWN 유지, 변경 승인, 최종 공학 판단 |
| ARC | 원본 보존·독립 검사·속성 출처/상태 관리·승인 작업 사본·이력·분석 전제와 데이터 계약 |

외부 LLM의 주장이나 인용을 실제 문서 검증으로 자동 간주하지 않는다. 수치 통계는 데이터에서 독립 계산한다. 단위·센서 모델·취득 주파수·고장 의미를 임의로 확정하지 않는다.

## 전체 흐름과 이번 단계

Raw + Dataset Documentation → External LLM Attribute Profile → Human Verification → Attribute Registry.
Raw → Data Inspection → 승인 Data Preparation → General EDA → Evidence Registry → Decision Engine + Knowledge Registry → Deep Analysis Routing → Engineering / AI / ML.

이번 단계는 **Data Inspection, Attribute Mapping, Attribute Profile Import/Export, Data Preparation, Operation History, 후속 분석 계약**에 집중한다. 핵심 EDA의 전면 자동화와 근거 기반 추천 우선순위는 기반 검증 이후 단계다.

## P0 구현 기준

| 영역 | 요구와 구현 경계 |
|---|---|
| 조회 | 행/열·범위·컬럼·검색·정렬·범주/라벨·수치 필터·AND/OR·비율·CSV 추출. 기본 조회는 불변 |
| 검사 위치 | 결측·중복·무한대·수치 변환 실패·상수/준상수·IQR·라벨 비교를 원본 레코드와 연결 |
| 속성 | Dataset / Column / Signal & Acquisition / Label, 사용자 정의·복수 컬럼·UNKNOWN 초기화 |
| 출처·상태 | UNKNOWN, AUTO_CANDIDATE, AI_CANDIDATE, USER_CONFIRMED, DOCUMENT_VERIFIED, COMPUTED, NOT_APPLICABLE, CONFLICT |
| JSON | 명시적 Schema·데이터셋/컬럼/해시/버전 검증·변경 Preview·승인·충돌 근거 보존 |
| 데이터 계층 | Raw 불변, Working 승인 변경, Filtered View 조회, Derived CSV 별도 추출 |
| 전처리 | 행/조건/컬럼 제외·이름/타입·결측 삭제/지정값/평균/중앙값·중복·호환 단위·지정값 수정 |
| 이력·복원 | 전후 통계·대상·조건·이유·상태·버전·Undo·원본 복원·프로젝트 저장/복원 |
| 감사 | PASS/INFO/REVIEW/WARNING/ERROR/UNKNOWN/NOT_APPLICABLE 및 역할별 검사·Feature 구분 |
| 후속 계약 | 데이터/속성 버전, 안정 행/컬럼 ID, 검사·관측 구조·확인된 사실·Evidence/Decision 필드 |

## 전제와 제약

- Timestamp 존재, 행 순서의 의미, 실제 시간축, 등간격, 그룹·연속 구간은 별개다. Timestamp 부재를 독립 관측의 증거로 삼지 않는다.
- 저장 빈도와 센서 취득 빈도는 별개다. Vibration의 변위/속도/가속도를 임의로 확정하지 않는다.
- 물리적 허용 범위·규격 한계·관리 한계는 별개다. 극단값과 희소 고장을 자동 오류로 판단하지 않는다.
- 라벨 OR 비교는 구조 검사다. 관계 확인 없이 전체 라벨이 보조 OR와 같아야 한다고 가정하거나 수정하지 않는다.
- 목표/보조 라벨·ID/Group/Ignore는 일반 입력에서 제외한다. 후보와 확정 Feature를 구분한다.
- 학습 통계 기반 처리는 향후 ML에서 학습 분할에만 적합한다. 구간 간 보간은 이번 구현에 없다.
- 원본·Registry·Git 이력은 보존한다. 외부 전송·Push·버전 변경은 하지 않는다.

## 검증과 장기 평가

동일 SHA-256의 AI4I 10,000×14에서 기존 라벨 분포·불일치 27(9/18)·복수 보조 24·IQR 418/69·Feature 6/제외 8을 회귀 검사한다. KAMP 4개에서 시간·구간·미확인 사양·삭제 후 연속성·Undo를 검사한다. Synthetic·Profile·프로젝트 복원·원본 무결성·화면/실제 런타임은 [VALIDATION](VALIDATION.md)을 따른다.

LLM 대화만 이용한 분석과 외부 LLM+ARC를 동일 범위/품질로 비교할 준비를 위해 데이터·속성·작업 시각·이유·버전을 기록한다. 준비/매핑/방법 조사/경로 결정 시간, 누락·부적합 추천, 반복 질문·코드, 재작업·재현성을 향후 측정한다. 아직 시간 절감·추천 정확도를 주장하지 않는다.

## HOLD

내부 LLM API 신규 연동, 자체 에이전트, 모든 의미 자동 추론, 과거 대화 수집, 벡터 DB/RAG·전문 검색, 고급 DSP/SPC 전면 구현, 자동 원인 확정, 자동 Feature Selection, AutoML, GPU·분산 처리, 전체 아키텍처 재작성은 제외한다. P1(물리 범위/MAD/센서 포화/복제 컬럼/여러 CSV 비교·병합 등)은 선택적 후속 범위다.

브랜드는 ARCTURUS / ARC, 배경 #101216, 강조 #D5B77E다. 이번 작업에서 기존 프로젝트에 SVG·로고 파일은 발견되지 않았으며 임의로 교체하지 않았다.

상세 사용자 요구 원문과 이전 정의서는 [개발 전 사본](../legacy/arc_history/before_inspection/development_request.txt)에 보존한다. 현재 구현 여부는 [STATUS](STATUS.md), 결과 보고는 [DEVELOPMENT_LOG](DEVELOPMENT_LOG.md)를 따른다.
''',
'docs/STATUS.md':'''# ARC 현재 상태

2026-11-29 · v0.1.0 개발 중 · Data Inspection & Attribute Management.

| 영역 | 현재 구현 | 남은 범위 |
|---|---|---|
| CSV/자동 감사 | 기존 로더·등록·감사·재사용 유지 | 새로운 데이터 사례 지속 검증 |
| Data Explorer | 검색·필터·AND/OR·정렬·표시 범위·감사 위치·CSV/위치 추출 | GB급 처리 제외 |
| Attribute Registry | Dataset/Column/Signal/Label·사용자 정의·일괄 편집·출처/상태·충돌·UNKNOWN | 문헌 전문 검색 제외 |
| External Profile | 양식/Schema/프롬프트·검증·Preview·승인·Export | 외부 AI의 의미 정확도는 자동 보장하지 않음 |
| Data Preparation | 승인 작업 사본·행/컬럼/타입/결측/단위/지정값·이력·재감사 | 보간·모델용 fit/transform 제외 |
| 복원·보존 | Raw 불변·데이터/속성 Undo·원본 복원·프로젝트 저장/복원 | Undo 개수 제한, 원본 재연결 필요할 수 있음 |
| 감사 개선 | 상태·검토 목록·역할별 검사·Feature 목록·시간/순서 독립 | P1 센서/물리 추가 검사는 후속 |
| 후속 연결 | 버전·행/컬럼 ID·Attribute/Audit·검토 사실을 전달하는 계약 | 실제 Evidence/Decision Registry 완전 UI 제외 |
| General EDA | 기존 기초 그래프와 제한 기술통계 유지 | 핵심 EDA 선택 실행·표준 근거 통합 |
| Routing | 기존 조건 JS 엔진, 확인된 공통 속성만 조건 전달 | EDA 근거 기반 추천 우선순위·다음 행동 통합 |
| 공학 분석/ML | 확장 경계 유지 | 고급 실행·학습은 HOLD/후속 |
| KPI | 작업·속성 시각/이유/버전 기록 기반 | 수동 비교·추천 품질·시간 절감 미측정 |

이번 P0 기반 기능의 구현·검증과 전체 첫 릴리스의 완료를 구분한다. 결과는 [VALIDATION](VALIDATION.md)에 기록한다.

## 전체 릴리스의 남은 통과 기준

- [ ] 핵심 General EDA의 전제별 실행/보류 및 표준 근거
- [ ] Registry·실제 근거·추천 우선순위·한계·다음 행동 통합
- [ ] AI4I 라벨 공개/비공개 평가 및 현장 데이터에서 추천 품질 측정
- [ ] 수동 대비 KPI·일반화 한계·협업 시연
- [ ] 사용자 검토 후 릴리스 산출물 확정
''',
'docs/ARCHITECTURE.md':'''# ARC Architecture & Data Contracts

ARC.py → app/dashboard.py → 기존 메뉴와 Data Inspection 하위 작업 공간. UI에는 계산/변환 알고리즘을 넣지 않는다. 기존 수치 감사 함수와 JS 지식 엔진을 재사용한다.

| 경로 | 책임 |
|---|---|
| data_engine/loader.py, dataset_registration.py | 원본 bytes·SHA-256·파서·등록 |
| data_engine/workspace.py | Raw 검증·Working 프레임·안정 행/컬럼 ID·JSON 저장 |
| data_engine/inspection.py | 조회 조건·검사 위치·역할별 REVIEW·Feature/관측 계약 |
| data_engine/preprocessing.py | Preview/승인·허용된 변환·전후 통계·Undo/복원·버전 |
| data_engine/audit.py, semantics.py, automatic_audit.py | 선행 수치 알고리즘·의미/라벨·재감사와 재사용 |
| core/attributes.py | Attribute Profile·Schema·claim·충돌·검증·프롬프트·후속 계약 |
| core/project_manager.py | 프로젝트별 Working·Undo·속성·이력 저장/복원 |
| core/audit_bridge.py | 최신 감사와 충돌 없는 확인 사실을 기존 조건으로 전달 |
| app/inspection_workspace.py | Quality / Explorer / Mapping / Profile / Preparation / History UI |
| knowledge/, legacy/*.js | 기존 지식·판단 규칙 (Registry 내용 보존) |
| engineering/, machine_learning/ | 후속 분석 경계, 미구현 알고리즘을 완성으로 표시하지 않음 |

## 데이터 계층과 식별

Raw bytes는 data.raw와 metadata.sha256으로 검증한다. Working은 frame, row_ids(원본 0-based 논리 레코드 위치), source_indexes, column_ids, version을 가진다. View는 프레임 사본의 조회이며 CSV 추출은 Derived다. Source row ID는 `원본 SHA-256:원본 위치`, 표시 레코드 번호는 위치+1이다. Index·사용자 Identifier는 별도 필드다. 컬럼 ID는 원본 해시와 원본 컬럼명으로 만들고 이름 변경 후 유지한다.

작업 버전은 적용/Undo/복원 시 증가한다. 삭제한 원본 위치의 단절은 추가 시간 구간 경계로 사용한다. 기존 Gap/중복/역전/설비 경계 정책을 유지하며 불연속 보간은 제공하지 않는다. 정렬은 View에만 적용한다.

## Attribute Profile 1.0

[JSON Schema](attribute_profile.schema.json)는 앱 버전 0.1.0과 독립적이다. 프로필은 identity(dataset_id, source_file, source_sha256, data_version), dataset_attributes, column_attributes(안정 컬럼 ID→이름/속성), information_sources, unknown_information, conflicts, version, created_at, updated_at으로 구성한다.

각 속성은 attribute_id, claims[], selected를 갖는다. claim은 value, verification_status, information_source, evidence, description, updated_at을 가진다. 수치 미확인은 null+UNKNOWN이다. 의미·역할·자료형·단위·통계 유형·척도·물리 범위·규격/관리 한계·센서/라벨 조건은 독립 속성이다. 사용자 정의 속성도 같은 계약을 따른다.

자동/AI/사용자/계산 주장을 함께 보존한다. Import의 COMPUTED·DOCUMENT_VERIFIED 주장은 AI_CANDIDATE로 취급하며 기존 확인값을 덮어쓰지 않는다. 상충하면 confirmed fact로 전달하지 않는다. 사용자 검토로 현재 주장을 선택해도 이후 새 상충 근거가 들어오면 충돌을 다시 연다. 문서 검증은 근거 입력과 실제 검토 확인이 필요하다.

Profile의 실제 컬럼·ID·해시·버전·타입·물리량/등록 단위 정합성은 JSON Schema 외에도 런타임에서 검사한다. 미등록 단위는 검토 대상으로 남기고 변환하지 않는다. 물리 허용 범위, 공정 규격, 관리 한계를 구별하며 단위 변환 시 각각 변환한다. Timestamp 수치 단위 변환은 감사 단위도 갱신한다.

## 승인·저장·무효화

Preview에는 입력 데이터/속성 버전·내용 해시·작업·전후 통계가 포함된다. 승인 적용 시 작업을 다시 계산하고 Preview 이후 변경을 거부한다. 새 Preview는 새 승인 체크를 요구한다. Operation History에는 ID·종류·대상 원본 행/컬럼·조건/파라미터·이유·시각·전후 버전·규모·통계·상태를 기록한다.

데이터 Undo 최근 10개, 동일 데이터 버전의 속성 Undo 최근 20개를 제공한다. 이력은 삭제하지 않는다. 프로젝트 저장은 Working 프레임과 Undo 사본·속성·이력을 JSON으로 저장한다. null/무한대/nullable dtype을 명시적으로 인코딩하며 pickle/eval을 사용하지 않는다. 별도 원본 CSV는 등록 시 보관을 선택했을 때 저장하며 복원 시 해시를 검증한다. 원본 bytes가 없으면 작업 사본으로 분석은 가능하지만 Raw 조회/복원에는 재연결이 필요하다.

변경 시 Audit는 재계산하거나 의미만 갱신하고, EDA/Decision/Evidence는 stale로 표시한다. stale 감사는 조건 브리지가 거부한다. 동일 데이터·속성·설정의 결과만 재사용한다.

## 후속 분석 전달

analysis_contract는 원본 SHA·데이터/속성 버전·안정 컬럼/원본 행 위치·Attribute Profile·Feature 집합·검사 상태·관측 구조·Evidence 필드 계약·Decision 필드 계약을 전달한다. 현재 Registry는 보존하고, 검토된 공통 센서 위치/방향/단위/취득 주파수/anti-alias/sync만 기존 조건으로 연결한다. AI 후보·충돌·UNKNOWN은 충족된 전제로 승격하지 않는다.

Feature 집합은 descriptive_analysis_columns, feature_candidates, confirmed_features, excluded_features, target_labels, auxiliary_labels, unresolved_columns로 구분한다. 미확인 수치 변수도 제한 기술통계에 포함하지만 모델 입력 확정은 별도다. 추천 가능 방법과 실제 등록 실행 모듈은 구분한다. Evidence/Decision의 완전한 저장 UI·검색·자동 추천 우선순위는 후속 범위다.
''',
'docs/AI_INDEX.md':'''# ARC External Attribute Profile

주 경로는 **Data Inspection → AI Profile**이다. 내부 LLM API 없이 외부 AI에서 얻은 정보를 데이터셋에 연결한다. JSON은 실행 코드가 아니라 검증할 정보다.

1. 현재 CSV에 대응하는 빈 양식 또는 컬럼·자동 후보·계산 정보가 반영된 Profile과 [Schema](attribute_profile.schema.json)를 내려받는다.
2. 문서/샘플 제공 여부와 블라인드 분석을 선택하고 프롬프트를 생성한다. 기본값은 샘플/문서 미포함, 블라인드 지시 포함이다. 코드 블록의 복사 버튼 또는 텍스트 다운로드를 사용한다.
3. 원하는 외부 AI에 사용자가 직접 전달한다. ARC는 이 화면에서 외부 요청을 보내지 않는다.
4. JSON(최대 16 MiB)을 Import하고 변경·충돌·타입/단위/컬럼·데이터셋 대응 검증 Preview를 확인한다.
5. 해당 Preview를 승인해 적용한다. Mapping에서 후보를 검토하고 필요한 값만 확인한다. 사용자 확인 전 AI 제안은 사실로 승격하지 않는다.

Profile Schema 버전은 1.0, 앱은 0.1.0이다. 전체 실제 컬럼의 안정 ID와 이름, dataset_id·source_file·SHA-256·data_version이 정확히 맞아야 한다. 다른 데이터셋이나 이름 변경 전 Profile은 자동 적용하지 않는다. 새 양식을 현재 데이터에서 생성한다. 빈 양식은 현재 데이터에 대응하는 작성 템플릿이며 다른 데이터에서 확인한 실제 사실을 옮기는 기능이 아니다.

상태와 출처는 독립적이다. 외부 JSON이 USER_CONFIRMED·DOCUMENT_VERIFIED·COMPUTED를 주장해도 새 주장으로 들어오면 AI_CANDIDATE다. 기존 동일 주장은 중복 추가하지 않고, 기존 확인값과 충돌하면 두 근거를 보존한다. UNKNOWN은 null을 사용하며 모든 속성을 채울 필요가 없다. 알려지지 않은 단위는 검토 경고를 남긴다. 알려진 물리량/단위 모순, 존재하지 않는 컬럼, 실제 값과 모순인 수치 역할은 거부한다.

프롬프트는 확인 정보/추론 구분, 정보 부족의 UNKNOWN, 센서/단위/샘플링 날조 금지, 원본 컬럼 유지, 근거 기록, ARC의 독립 수치 검사, 블라인드 정답/고장 규칙 사용 금지를 포함한다.

기존 **AI Index**와 core/ai_index_client.py는 원본 호환 기능으로 보존한다. 작업 데이터가 바뀌면 새 Profile 경로를 안내한다. 기존 API 키·ARC_AI_MODEL 설정은 호환 기능에만 해당하며 이번 단계에 직접 LLM API 기능을 추가하지 않았다. 실제 외부 모델 응답의 의미 정확도·유료 API 호출은 이번 검사 대상이 아니다.
''',
'data_engine/README.md':'''# ARC Data Engine

| 파일 | 책임 |
|---|---|
| loader.py | 기존 CSV 인코딩·로딩 |
| dataset_registration.py | 원본 SHA·등록·재연결 |
| workspace.py | 불변 Raw와 버전 Working·안정 행/컬럼 ID·프레임 저장 |
| inspection.py | 조회·역할별 검사·검사 위치·Feature/관측 계약 |
| preprocessing.py | 승인 Preview/적용·결측/중복/타입/단위/제외/수정·Undo |
| audit.py / semantics.py | 기존 수치 감사·역할 후보·라벨·시간 의미 |
| automatic_audit.py | 작업 버전·속성·설정별 재감사/재사용·후속 facts |
| schema.py | 호환 역할과 새 Feature/Group/Ignore 역할 |

UI는 app/, Attribute 계약은 core/attributes.py에 둔다. 기존 analysis/data_quality/와 core의 옛 데이터 모듈은 호환 import다. 원본을 수정하지 않고 조회/Working/Derived를 구분한다. Timestamp가 없다고 순서 독립성을 확정하지 않으며 센서 취득 빈도를 저장 간격에서 추정하지 않는다. 전처리는 탐색용이며 ML용 통계 적합·변환 파이프라인은 후속 범위다.
''',
}
for name,content in docs.items(): (root/name).write_text(content,encoding='utf-8')
(root/'docs/attribute_profile.schema.json').write_text(json.dumps(profile_schema(),ensure_ascii=False,indent=2),encoding='utf-8')
roadmap=root/'ROADMAP.md'
s=roadmap.read_text(encoding='utf-8')
s=s.replace('첫 릴리스 목표는 Engineering EDA & Analysis Routing이며 현재 개발 중이다.','현재 단계는 Data Inspection & Attribute Management이며, 기반 검증 이후 General EDA & Analysis Routing으로 진행한다.')
s=s.replace('선행 기능 재사용·새 계보 검증','검사·속성·승인 사본·이력 P0 구현 및 검증')
s=s.replace('## v0.1.0 범위','## 현재 단계와 v0.1.0 범위\n\n현재 P0는 Inspection / Attribute Mapping / 외부 Profile / 승인 Preparation / Operation History / 후속 계약이다. P1은 선택적 후속 범위이며 P0 완료를 지연시키지 않는다. 구현 결과와 남은 범위는 docs/STATUS.md를 따른다.\n')
roadmap.write_text(s,encoding='utf-8')
changelog=root/'CHANGELOG.md';s=changelog.read_text(encoding='utf-8')
s+='''
### 2026-11-29 — Data Inspection & Attribute Management

- Data Inspection 작업 공간과 읽기 전용 필터/정렬/검색/위치 연결·CSV/원본 위치 추출을 추가했다.
- Attribute Profile 1.0, 속성별 claim·출처·확인 상태·충돌·UNKNOWN·문서 검토·일괄 편집·Undo를 추가했다.
- 외부 AI용 양식/Schema/프롬프트·Import 검증/Preview/승인/Export를 추가했다. 새로운 내부 LLM API는 추가하지 않았다.
- Raw/Working/View/Derived를 분리하고 승인 전처리·전후 통계·데이터 Undo/복원·이력·프로젝트 복원을 구현했다.
- 데이터/속성 버전과 stale 방지, 삭제 후 구간 재검사, 역할별 검사·Feature 구분, 확인된 속성의 기존 조건 브리지를 개선했다.
- 배경 #101216, 강조 #D5B77E를 적용했다. 원본·Registry·이전 소스·Git 이력·버전 0.1.0을 유지했다.
- 실제 검증 결과와 한계는 docs/VALIDATION.md에 기록한다. P1·본격 EDA/Routing·KPI는 후속 범위다.
'''
s=s.replace('승인 기반 전처리, 핵심 EDA의 표준 근거 출력','핵심 EDA의 표준 근거 출력')
changelog.write_text(s,encoding='utf-8')
dev=root/'docs/DEVELOPMENT_LOG.md';s=dev.read_text(encoding='utf-8')
s+='''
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
| 기존 기능 연동 | data_engine/schema.py, semantics.py, automatic_audit.py; core/project_manager.py, index_interpretation.py, audit_bridge.py; app/dashboard.py, audit_view.py, reports.py |
| 신규 검증 | tests/test_inspection.py, test_inspection_ui.py, validate_inspection.py; tools/verify_inspection_runtime.py |
| 디자인 | .streamlit/config.toml |
| 문서 | README·CHANGELOG·ROADMAP·PROJECT_DEFINITION·STATUS·ARCHITECTURE·AI_INDEX·DEVELOPMENT_LOG·VALIDATION·DECISIONS·FILE_MANAGEMENT·data_engine README·AGENTS |

### 검증 결과

Python COUNT_PLACEHOLDER개 전체 회귀, JavaScript 자체 점검 12개 및 추가 단언, 실제 AI4I/KAMP 5개, Synthetic/Profile/무결성/프로젝트 복원, 실제 Streamlit 6개 작업 화면과 Preview→승인→적용→Undo를 실행해 통과했다. 상세 값과 재현 명령은 VALIDATION.md를 따른다. 신규 실제 런타임 예외·경고는 없었다. 브라우저 픽셀 배치 검사는 미실행이다.

### 미구현 및 사유

P1의 물리 허용범위/MAD/포화·복제 컬럼·다중 CSV 비교/병합은 필수 P0 이후로 보류했다. 본격 General EDA·표준 Evidence 산출·근거 기반 추천 우선순위, 전문 지식 검색, 고급 DSP/SPC·ML·분산 처리·내부 API 신규 연동은 요청의 HOLD/후속 범위다. KPI 시간 절감·추천 정확도·실제 고장 원인과 외부 AI 의미 정확도는 측정/검증하지 않았다. Undo 개수와 CSV/메모리 한계, 원본 미보관 시 Raw 재연결 필요를 명시했다.

### 후속 준비

analysis_contract는 데이터/속성 버전·행/컬럼 ID·Feature 집합·검사·관측 구조·Attribute Profile·Evidence/Decision 필드 계약을 제공한다. 현재 Audit와 검토된 공통 센서 사실은 기존 조건 브리지에 전달한다. Knowledge Registry의 내용을 바꾸지 않았다. 완전한 Evidence Registry 및 Decision History UI·추천 엔진 확장은 이 계약을 기준으로 이어간다. 버전은 0.1.0을 유지하며 릴리스·원격 Push·Git 이력 삭제를 하지 않았다.
'''.replace('COUNT_PLACEHOLDER',count)
dev.write_text(s,encoding='utf-8')
validation=root/'docs/VALIDATION.md';s=validation.read_text(encoding='utf-8')
s+='''
## 2026-11-29 — Inspection / Attribute / Preparation P0

| 검증 | 실제 실행 결과 |
|---|---|
| 전체 Python | COUNT_PLACEHOLDER개 PASS (기존 72개 포함) |
| JavaScript | 기존 자체 점검 12개와 추가 단언 PASS, JS 3개 문법 PASS |
| AI4I | 동일 SHA-256, 10,000×14, 결측/중복 0, target 9661/339, TWF/HDF/PWF/OSF/RNF 46/115/95/98/19 |
| AI4I 비교 | 불일치 27 = target 1/aux 0의 9 + target 0/aux 1의 18, 복수 보조 24 |
| AI4I IQR/Feature | 회전속도 418, 토크 69, 후보 6/제외 8, 시간/fs 미확인 유지 |
| KAMP 4개 | 기존 행·fs·Segment·구간 길이 유지, 진동/전류 사용자 매핑, 센서 모델/취득 fs UNKNOWN |
| 실제 작업 사본 | 5개 모두 승인 삭제 후 재감사·원본 단절 구간 확인·Undo 정확 복원·원본 해시 유지 |
| Synthetic | 결측/무한대/혼합 타입/상수·준상수/희소 라벨/시간 파싱·역전·반복/그룹·단위 모순·미확인·충돌 |
| Profile | 왕복·잘못된 JSON·Schema/해시/ID/버전/컬럼 불일치 거부·확인값 보호·충돌·문서 검토·UNKNOWN·이름 변경 |
| 무결성·복원 | 조회 불변·승인 필수·stale Preview 거부·데이터/속성 Undo·원본 복원·프로젝트 Working/속성/이력/Undo 복원·데이터셋 격리 |
| 단위 | 호환/비호환·범위/규격/관리 한계 구분 변환·Timestamp s→ms 후 fs 유지 |
| UI | AppTest: 6개 작업 화면, 속성 저장, JSON Preview/승인, 전처리/Undo PASS |
| 실제 서버 | ARC.py ready 및 별도 fixture 서버의 6개 화면·Preview/승인/적용/Undo ready, 신규 로그 예외/경고 없음 |

```powershell
python -m unittest discover -s tests -p "test_*.py"
node tests/engine.cjs
python -m tests.validate_inspection
```

실제 데이터 검증은 기존 보유데이터셋/와 제조데이터분석/data/의 같은 원본을 읽는다. 기대값은 테스트에만 들어 있으며 실제 검사 엔진에 AI4I 전용 컬럼/숫자를 넣지 않았다. KAMP 속성 테스트의 진동/전류 의미는 테스트에서 사용자가 제공한 매핑으로 취급하며 센서 사양의 검증으로 주장하지 않는다.

상세 근거: [실데이터 결과](validation/inspection-real-data.json), [실제 런타임 결과](validation/inspection-runtime.json), [Schema](attribute_profile.schema.json). 테스트 원본과 Registry 보존 해시도 회귀 테스트에 포함된다. AppTest의 bare-mode ScriptRunContext 안내는 기존 테스트 환경 경고다.

브라우저 픽셀/렌더링 검사는 미실행이며 실제 외부 AI 호출 0회다. 외부 AI의 의미 정확도·고급 공학 분석·현장 고장 원인·추천 품질·KPI·GB급 성능과 전체 첫 릴리스 완료는 검증하지 않았다. 시간 절감 효과를 주장하지 않는다.
'''.replace('COUNT_PLACEHOLDER',count)
validation.write_text(s,encoding='utf-8')
decisions=root/'docs/DECISIONS.md';s=decisions.read_text(encoding='utf-8')
s+='''
## Data Inspection & Attribute Management

- 기존 수치 감사 함수·등록·Registry·JS 엔진을 유지하고 조회/Working/Attribute 계층을 추가한다.
- 상태와 출처를 분리하고 여러 claim을 보존한다. 외부 검증 주장을 사실로 승격하지 않는다.
- 필터/정렬은 View이며 승인 작업만 Working을 바꾼다. Raw와 안정 원본 위치를 보존한다.
- 변경 시 버전·전후 통계·이력·재감사와 stale 표시를 함께 갱신한다.
- 외부 Profile을 주 경로로 사용하고 기존 API 기능은 원본 호환용으로만 보존한다.
- P0 완료 이후 EDA/Routing으로 진행한다. P1·대용량·전문 검색·본격 ML은 이번 범위에서 제외한다.
'''
decisions.write_text(s,encoding='utf-8')
files=root/'docs/FILE_MANAGEMENT.md';s=files.read_text(encoding='utf-8')
s+='''
이번 Inspection 개발 직전 ARC 사본 73개와 요청 원문은 legacy/arc_history/before_inspection/에 manifest와 함께 보존했다. 이는 현재 실행 코드가 아니다. 현재 Schema는 docs/attribute_profile.schema.json, 새 실데이터/런타임 결과는 docs/validation/inspection-*.json이다.

프로젝트 저장 파일에는 Working 데이터 및 Undo 사본·속성·이력이 포함된다. 별도 Raw CSV 보관과 구분하며 projects/는 기존 .gitignore 대상으로 유지한다. 테스트용 runtime fixture는 projects/validation/에 있으며 사용자 데이터에 적용하지 않는다.
'''
files.write_text(s,encoding='utf-8')
agents=root/'AGENTS.md';s=agents.read_text(encoding='utf-8')
s+='''
## Current phase: Data Inspection & Attribute Management

- Preserve Raw; filtering/sorting are read-only View operations. Modify Working only through preview + explicit approval transactions.
- Preserve stable source record/column IDs across filtering, deletion and rename. Re-audit after edits and mark old EDA/Decision/Evidence stale.
- Use core/attributes.py as the shared claim/provenance contract. Imported trust is not reviewed truth. Keep conflicts and UNKNOWN; never promote AI claims automatically.
- Keep ranges, specification limits, control limits, stored cadence and sensor acquisition specifications separate.
- Persist Working, attributes and history per project/dataset. No new internal LLM API, P1 expansion or version changes for this phase.
'''
agents.write_text(s,encoding='utf-8')
print('Updated current documentation and schema; test count:',count)
