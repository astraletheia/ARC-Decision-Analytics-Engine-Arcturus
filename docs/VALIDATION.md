# ARC Validation

버전 0.0.1 개발 기반의 이름·경로 전환 및 계승 기능 회귀를 검증한다. 과거 버전 검증은 legacy/alt_history/docs/에 보존하며 ARC의 신규 결과로 간주하지 않는다.

## 재현 명령

ARC 폴더에서 기존 streamlitenv 환경으로 실행한다.

```powershell
python -m unittest discover -s tests -p "test_*.py"
node tests/engine.cjs
python -m tests.validate_automatic_audit
```

실데이터 검증 스크립트는 상위 작업 폴더의 보유데이터셋/ 내 AI4I와 제조데이터분석/data/ 내 기존 KAMP CSV 4개가 필요하다. 없으면 해당 파일을 제공해야 하며 모의 데이터 통과로 대체하지 않는다.

기초 회귀가 통과하더라도 승인 전처리·전체 EDA 근거 통합·추천 KPI·물리적 타당성·고장 원인 정확도·실제 AI 호출·대용량 처리·전체 v0.0.1 릴리스 완료를 뜻하지 않는다.

## 2026-11-29 — v0.2.0 Release Finalization

전체 시스템은 v0.2.0 Stable Intelligence Core Foundation으로 확정한다.

`practice_data/`의 AI4I와 KAMP 원시 CSV는 본격 실증용 LAW 데이터로 분리하며 이번 릴리스에서 수정하거나 Git 추적하지 않는다.

검증 대상은 기존 151개 Python 회귀, JavaScript 엔진 자체 점검, AI4I 독립 수치 10개 지표이다. 전체 LAW Working Dataset 실증과 추천 품질 측정은 후속 버전으로 이관한다.

## 2026-11-29 — v0.1.2 Release Finalization

| 검사 | 결과 | 근거 |
|---|---|---|
| Python 전체 회귀 | PASS, 151개 | `python -m unittest discover -s tests -p "test_*.py"` |
| JavaScript 엔진 | PASS | `node tests/engine.cjs` |
| AI4I 독립 수치 | PASS, 10개 지표 | 허용 오차 절대/ 상대 1e-6 |
| 복합 규칙 | PASS | Aggregate TRUE/FALSE/UNKNOWN과 Leaf Trace 분리 |
| Evidence Identity | PASS | 모든 Track의 Dataset/SHA/버전/Target Column ID 검증 |
| Blind 실증 범위 | 한계 명시 | 전체 Approved Working Dataset 재실행은 v0.1.3 이관 |

v0.1.2는 과거 개발 스냅샷이 아니라 최종 검증된 Intelligence Core 개발 릴리스로 기록된다. 추천 precision/recall, LLM 대비 KPI, 현장 일반화는 미측정이다.

## 2026-11-29 — v0.1.2-dev Intelligence Core Foundation

| 검사 | 결과 | 근거 |
|---|---|---|
| 전체 180개 Registry Method 탐색 | PASS | 사전 Method ID 지정 없이 후보와 제외 근거 평가 |
| Evidence Matching | PASS | Evidence Type·Physical Quantity 기반 후보 연결 |
| Blind 정보 격리 | PASS | 라벨 및 라벨 기반 Evidence가 Blind Context에 유입되지 않음 |
| 독립 수치 비교 | PASS | 허용 오차 내 10개 핵심 지표 PASS |
| 불일치 실패 종료 | PASS | 초과 또는 누락 시 검증 실패와 종료 코드 2 |
| 전체 Python 회귀 | PASS, 136개 | 신규 Intelligence 및 기존 기능 회귀 |

실제 추천 정확도와 재현율은 독립 적합 방법론 기준 목록이 없어 미검증이다. 전체 방법론 실행 모듈과 현장 일반화도 미검증이다.

## 2026-11-29 — AUDIT-002 Final Stabilization

복합 규칙 Trace는 AND/OR/NOT/IF의 aggregate/leaf 상태를 분리했고, Evidence 매칭 규칙은 선언형 JSON으로 이동했다. UI의 단변량·관계·그룹·파생변수 계산을 공통 Evidence 계약에 연결했다.

최신 전체 Python 회귀와 AI4I 실증 재실행 결과는 [AUDIT-002 보고서](experiments/ARC-EXP-001/v0.1.2/AUDIT-002.md)에 기록한다. 현재 Blind Working Dataset 전수 재실행과 추천 precision/recall은 미완료다.

## 2026-11-29 — ARC-EXP-001 판정 보정 검증

| 검사 | 결과 | 근거 |
|---|---|---|
| Python 전체 회귀 | PASS, 131개 | `python -m unittest discover -s tests -p "test_*.py"` |
| D06 결측 사실 전파 | PASS | Audit의 컬럼별 missing_count가 있으면 `missing_checked=YES`; 의미적 라벨 확인과 분리 |
| D07 정적/시간 축 분기 | PASS | Timestamp가 NO인 tabular 자료는 정적 운전영역 검토 가능; 시간 변화점은 계속 제한 |
| 독립 AI4I 수치 | PASS | [exp001-independent-reference.json](validation/exp001-independent-reference.json), 허용 오차 1e-6 |
| Evidence / Trace 산출 | PASS | [actual_exp001_evidence.json](experiments/ARC-EXP-001/actual_exp001_evidence.json) |
| Blind Track 범위 | PASS | 목표·보조 라벨과 식별자가 일반 Feature와 Evidence 범위 밖 |

독립 수치 비교에서 핵심 Pearson/Spearman, 기술통계, 실패군 평균, 회전동력과 온도차가 문서 기준과 허용 오차 내 일치했다. P-value 미계산, 관측 독립성 미확인, 통계적 사후 해석과 고장 원인은 미검증 항목으로 남는다.

## 2026-11-29 — 새 계보 전환 검증

| 검사 | 결과 | 근거·범위 |
|---|---|---|
| Python 회귀 | PASS, 72개 | 기존 68개 + ARC 정체성·보존·링크·미출시 상태 4개 |
| JS 엔진 | PASS, 자체 점검 12개 및 추가 단언 | tests/engine.cjs, 계층·조건·SPC 전제·검증 근거 연결 |
| JS 문법 | PASS | engine.js, dashboard.js, adapter.js |
| 실제 CSV | PASS, 5개 | AI4I 1개 + KAMP 관련 기존 CSV 4개 |
| 원본 불변 | PASS | CSV 입력 SHA-256 전후 일치, 외부 AI 호출 0회 |
| 과거 자산 보존 | PASS | 재정립 직전 82개 사본·이관 문서 해시, 이전 소스·Registry 동일성 |
| 현재 문서 링크 | PASS | README·로드맵·체인지로그·docs의 로컬 Markdown 링크 |
| 실제 Streamlit 런타임 | PASS, ready | ARC 제목·v0.0.1·아크투러스·개발 중 표시, 예외 없음 |
| HTML 내보내기 | PASS | ARC.py --export-html, ARC 이름·버전·JS 연결 토큰 검사 |

| 데이터 | 행 수 | 결과 |
|---|---:|---|
| ai4i2020.csv | 10,000 | PASS |
| press_data_normal.csv | 20,000 | PASS |
| outlier_data.csv | 600 | PASS |
| preprocessed_data.csv | 20,599 | PASS |
| 10_04_manifest_all.csv | 20,599 | PASS |

AI4I에서 Timestamp와 샘플링 주파수를 미확인으로 유지하고 일반 Feature는 6개, 전체/개별 고장 라벨 불일치 27건을 보존했다. 신뢰·의미를 확인한 라벨 설정 시 Mixed를 적용하며 불일치는 자동 수정하지 않는다. KAMP의 기존 행 수·구간·저장 주파수·구간 길이는 레거시 수치 기준과 대조했다. 동일 입력 재진입 시 재감사하지 않고 의미 설정 변경 시 수치 재스캔 없이 갱신한다.

수치 결과는 [v0.1.0-baseline.json](validation/v0.1.0-baseline.json), 런타임 확인은 [v0.1.0-runtime.json](validation/v0.1.0-runtime.json)에 저장했다. AppTest 및 agent API는 화면 동작·출력을 확인하며 브라우저의 픽셀 배치 검증은 포함하지 않는다. 테스트에서 발생하는 bare mode의 ScriptRunContext 안내는 테스트 환경의 기존 경고이며 실제 서버 로그에는 신규 경고·예외가 없었다.

## 2026-11-29 — Inspection / Attribute / Preparation P0

| 검증 | 실제 실행 결과 |
|---|---|
| 전체 Python | 115개 PASS (기존 72개 포함) |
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

## 2026-11-29 — ARC-EXP-001 초기 검증

| 검사 | 결과 | 근거 |
|---|---|---|
| 전체 Python + Streamlit | PASS, 127개 | Streamlit 1.67.0 환경의 `test_*.py` 전체 회귀 |
| EDA 합성 데이터 | PASS | Mean/Median/Std/IQR/Pearson/Spearman/Group 통계 |
| 파생변수 합성 데이터 | PASS | 회전동력·온도차·회전 기본주파수 및 단위 음수 테스트 |
| Decision/Route | PASS | UNKNOWN을 충족으로 승격하지 않고 BLOCKED/UNKNOWN/RECOMMENDED를 분리 |
| Evidence | PASS | Dataset/Attribute/Column/Parameter 변경 시 stale 판별 |
| Spearman 의존성 | PASS | 선택 라이브러리 없이 순위 기반 Pearson으로 계산 |

AI4I 독립 기준 분석은 10,000행·14컬럼·결측 0·중복 0, SHA-256 `dc6630cd9b1f0f853922fad78a1b6436570d3f1ec863f1dd5c4340ac56bc8a8e`를 확인했다. 숫자 관계와 라벨 분포는 [REFERENCE_ANALYSIS](experiments/ARC-EXP-001/REFERENCE_ANALYSIS.md)에 기록했다.

미검증: AI4I Track A/B 사용자 화면 실행, 속성 기반 자동 파생변수 대응, Evidence 프로젝트 영속화 실사용 검증, 라벨 누수 평가, 추천 Precision/Recall/KPI, 현장 데이터와 고장 원인 검증.

## 2026-11-29 — AI4I 직접 실행

| 검사 | 결과 |
|---|---|
| 원본 등록 및 감사 | PASS: 10,000×14, 결측 0, 중복 0, SHA-256 일치 |
| Track A 라벨 감사 | PASS: 정상 9661, 고장 339, 보조 라벨 불일치 27건 보존 |
| Track B 라벨 격리 | PASS: 목표·보조 라벨이 일반 Feature에서 제외 |
| General EDA | PASS: 단변량 및 Pearson/Spearman 관계 계산 |
| Mechanical Power | PASS: 10,000행 계산; mean 6279.745 W |
| Temperature Difference | PASS: 10,000행 계산; mean 10.001 K |
| Shaft Frequency | PASS: 10,000행 계산; mean 25.646 Hz |
| Project/Evidence 복원 | PASS: 원본 재연결, Profile 및 3 Evidence 복원 |
| 시간·DSP 차단 | PASS: V06/S14/D07은 실제 시간축 또는 원파형 미확인으로 차단 |

AI4I 직접 실행에서는 추천 Precision/Recall/KPI와 물리적 고장 원인을 검증하지 않았다.
