# ARCTURUS / ARC v0.0.1 프로젝트 정의

- Full Name: **Analysis Routing Core — 분석 경로 결정 엔진**
- Classification: Engineering Analysis Accelerator
- Current Phase: **Data Inspection & Attribute Management**
- Version: **0.2.0, Intelligence Core Foundation / Stable Development Release**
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
