# Validation — 2026-11-29

## V2.2.4 — Automatic Data Audit Workflow

| 실행 / 검사 | 실제 결과 | 상태 |
|---|---|---|
| `python -m unittest discover -s tests -v` | **63 test methods PASS / 0 FAIL / 0 SKIP** | PASS |
| `node tests/engine.cjs` | 기존 자체검사 12건 및 추가 assertion 통과 | PASS |
| `python -m tests.validate_automatic_audit` | 실제 AI4I + KAMP CSV 4종 자동 경로 및 재사용 검증 | PASS |
| `python -m compileall -q app core analysis` | 구문 오류 없음 | PASS |
| AppTest + 실제 ai4i2020.csv | 등록 → 자동 감사 → Data Audit 이동 → 메뉴 왕복 후 run_count=1 유지 | PASS |
| 부분 갱신 | 라벨 의미 확인 후 Mixed 반영, compute_profile 전체 재검사 없이 semantic_update | PASS |
| 오류/복원/격리 | 잘못된 설정은 이전 결과 유지, 같은 실패 반복 방지, 해시 변경 감지, 저장 후 재검사 없이 복원, Dataset/프로젝트 간 격리 | PASS |
| Streamlit :8503 agent `/interact` | Overview, Data Manager, Data Audit, Reports 모두 ready | PASS |
| 실제 브라우저의 파일 선택 | AppTest에서 파일 선택 결과만 대체. 등록/계산/화면 코드는 실제 실행 | NOT RUN |
| 외부 AI 실호출 | 자동 감사는 AI 호출 없이 동작. 검증 중 외부 AI 호출 0회 | NOT RUN |

실제 파일 해시·행/Segment/fs·실행 범위와 재사용 결과는 VALIDATION_V2.2.4.json에 기록했다. AI4I는 합성 산업 벤치마크이며 KAMP 검증과 구분한다. 원본 파일은 수정하지 않았다.

- ai4i2020.csv: 10,000행, 시간축 없음, OR 불일치 27행 유지, 입력 후보 6개 유지. 등록 후 기본 감사 1회; 반복 조회 시 계산/완료 시각 유지. 명시적 라벨 의미·신뢰성 확인 뒤 라벨 부분만 갱신해 Mixed.
- press_data_normal.csv: 20,000행, 600 Segment, 저장 fs≈10 Hz.
- outlier_data.csv: 600행, 21 Segment, 저장 fs≈10 Hz.
- preprocessed_data.csv: 20,599행, 620 Segment, 저장 fs≈10 Hz, 최대 span≈4.9초.
- 10_04_manifest_all.csv: 20,599행, 시간축/Segment 없음.

기록한 계산 시간은 해당 환경의 단일 실행 관측치이며 파일 선택/등록 파싱/화면 렌더링 전체 시간을 뜻하지 않는다. 성능 보장이나 대용량 벤치마크로 사용하지 않는다. 테스트용 :8503 서버는 검증 후 종료하며, 기존 :8501 세션은 유지한다. 의미 미확인은 확인 질문으로 표시되지만 독립적으로 가능한 품질·분포 계산을 차단하지 않는다.

## V2.2.3 — Data Audit Semantic Correction

최종 검증은 VERSION=2.2.3으로 실행했다. 기존 원본 CSV와 Registry는 수정하지 않았다.

| 실행 명령 / 항목 | 예상 결과 | 실제 결과 | 상태 |
|---|---|---|---|
| `python -m unittest discover -s tests -v` | 역할/구조/라벨/기존 기능 정상 | **52 test methods PASS, 0 FAIL, 0 SKIP** | PASS |
| `node tests/engine.cjs` | 기존 판단 규칙·참조 보존 | 12 자체검사 및 scope/SPC/evidence 추가 assertion 통과 | PASS |
| `python -m tests.validate_v223` | 실제 AI4I 감사 + KAMP 수치 회귀 | AI4I + KAMP CSV 4종 모두 통과 | PASS |
| `python -m compileall -q ALT.py app core analysis` | Python 구문 정상 | 오류 없음 | PASS |
| `node --check legacy/engine.js`, dashboard.js, adapter.js | JS 구문 정상 | 오류 없음 | PASS |
| Streamlit :8503 agent `/interact` | 모든 메뉴가 ready | Overview, Data Manager, AI Index, Data Audit, Decision Engine, Knowledge, Reports 모두 ready | PASS |
| AppTest + 실제 ai4i2020.csv | 무시간축 감사부터 보고서/판단 이동, 결과 유지 | fs/Segment 없음, 라벨 불일치 27, 메뉴 이동 후 재계산 없음, 의미/신뢰성 확인 후 Mixed | PASS |
| Python 감사 → Node 원본 판단 엔진 | 비시계열 row 경로, 시간작업 강제 없음 | unit=row, time_series=NO; segment/cycle/period 작업 제외 | PASS |
| 실제 브라우저 파일 선택 및 클릭/스크린샷 | 사용자 브라우저 직접 조작 | 이번 검증은 AppTest/HTTP 기반; 직접 조작 안 함 | NOT RUN |
| 실제 AI API 호출 | 모델 의미 해석 검증 | 이번 범위 외, API 호출 안 함 | NOT RUN |

### AI4I 원본 파일 재감사

- 10,000행 / 14열. SHA-256 `dc6630cd9b1f0f853922fad78a1b6436570d3f1ec863f1dd5c4340ac56bc8a8e`.
- UDI=Identifier, Product ID=Product ID, Machine failure=Target Label, 고장 약어 5개=Auxiliary Label 후보. 이 후보값은 사용자 확정과 구분한다.
- 일반 입력 후보 6개: Type + 온도 2개·회전속도·토크·공구마모. 연속 수치 통계 5개. ID/라벨 제외.
- 목표 분포 0=9,661 / 1=339. 정상·고장 의미 및 라벨 신뢰성을 명시적으로 확인하지 않으면 Dataset=Unknown, 확인하면 Mixed.
- 복수 보조 라벨이 1인 행 **24개**, 목표와 OR(보조) 불일치 **27개**. 전체 행 위치와 방향별 개수는 VALIDATION_V2.2.3.json 및 별도 profile에 기록. 자동 수정 없음.
- Timestamp 없음 → 정형 데이터, 시간축·fs·Nyquist·시간 Segment 적용 불가. 행 순서를 실제 시간으로 간주하지 않음.
- 이 데이터는 UCI가 설명한 합성 산업 벤치마크다. KAMP 실측 데이터 검증과 구분한다. 출처는 V2.2.3.md에 기록.

### KAMP 회귀

기존 docs/KAMP_VALIDATION.json의 파일 해시·행 수·Segment 수·fs·중앙/최대 샘플 수·최대 span과 대조했다.

| 파일 | 행 수 | Segment | 결과 |
|---|---:|---:|---|
| press_data_normal.csv | 20000 | 600 | PASS |
| outlier_data.csv | 600 | 21 | PASS |
| preprocessed_data.csv | 20599 | 620 | PASS |
| 10_04_manifest_all.csv | 20599 | 시간축 없음 | PASS |

저장 fs≈10 Hz, 최대 구간 50샘플·4.9초 등 기존 수치 유지. KAMP 스크립트 실행/수정 없음.

### 해석 및 제약 검증

숫자/문자열/제품 ID, 이진 센서의 명시적 override, 일반 약어 보조 후보, 사용자/legacy/자동 Dataset 역할 구분, 신뢰성 없는 Mixed 확정 차단, 사용자 Normal과 확인된 Mixed 분포의 충돌, 라벨 없는 데이터, 결측 라벨의 불균형 계산 제외, Timestamp 없음과 명시적 None, 8종 구조의 미확인/적용불가 분기, 원본 불변, 표 중심 보고서 및 원래 JSON 다운로드 호환성을 검사했다.

원래 audit.md는 작업공간·Downloads에서 찾지 못했다. 원본 사용자 보고서를 읽었다고 주장하지 않으며, 수정 전 코드로 동일 CSV를 재감사해 projects/validation/v2.2.2에 보관했다. 현재 보고서는 projects/validation/v2.2.3에 저장했다. 사용자 입력은 여전히 의미 확인이 필요하며, 실제 브라우저 파일 선택은 미검증이다. AppTest bare-mode 경고는 출력되지만 테스트 실패는 없다.

## V2.2.2 AI Index extension

- `python -m unittest discover -s tests -v`: **38 methods PASS, zero FAIL**.
- `node tests/engine.cjs`: **12 legacy self-tests PASS**, plus scope/SPC/evidence regression assertions PASS.
- `python -m compileall -q app core analysis`: PASS.
- Dedicated Streamlit instance on localhost:8503, OpenAPI read once, agent `/interact`: initial ready and `widget_state.menu = AI Index` ready. Dedicated instance stopped after verification. User's localhost:8501 health remains ok.
- AI test cases: actual foreign-column names, strict schema generation, explicit sample opt-in, generated-response application, one repair, invalid mapping atomicity, evidence/units, missing/duplicate columns, stale hashes, undo, production-record classification, refusal/incomplete responses, duplicate JSON keys, nonfinite JSON, persisted specification and excluded API keys.
- Streamlit AppTest: simulated model generation → automatic mapping → AI time-column/unit defaults → actual internal audit → report screen PASS. No widget-default warning remains after the default initialization fix.
- Provider boundary mocked: **no live OpenAI inference was executed**, because no key/model configuration was provided. No actual manufacturing data was sent to an external service. Real-browser file-picker and semantic quality acceptance remain NOT RUN.
- New dependency declared: jsonschema >=4,<5; installed environment already has 4.26.0, so no installation or environment upgrade performed.

## V2.2.1 workflow fix

Executed `python -m unittest discover -s tests -v`: **24 test methods PASS, zero failures**. Added registration, duplicate recognition, raw reattachment, failed-parse isolation and Data Manager → Data Audit → Decision Engine next-button tests. AppTest uses the actual Streamlit page and click callbacks; OS/browser file selection remains NOT RUN. This supersedes the earlier 21-test count below for the latest revision.

This is a development release. V2.1 and V2.2 acceptance are not fully complete. See VALIDATION_V2.1.md for the extraction checkpoint.

## Environment

Windows, actual Conda environment streamlitenv: Python **3.11.18**, Streamlit **1.67.0**, pandas **3.1.1**, NumPy **2.4.6**, Node **26.13.1**. This differs from the proposed Python 3.11.8; no environment upgrade was performed.

## Executed

| Command/check | Expected | Observed | Status |
|---|---|---|---|
| `python -m unittest discover -s tests -v` | All tests pass | 21 test methods passed after fixes | PASS |
| `node tests/engine.cjs` | Legacy validation | 12 self-tests plus scope/SPC/evidence regression assertions pass | PASS |
| `node --check legacy/engine.js` etc. | Valid JS syntax | engine/dashboard/adapter parse | PASS |
| `python -m compileall -q ALT.py app core analysis legacy` | Valid Python | No errors | PASS |
| `python -m tests.validate_kamp` | Actual input audit | Four real files read, no scripts executed | PASS |
| Streamlit localhost `/_stcore/health` | ok | ok | PASS |
| Streamlit agent `/interact` `{}` | ready | ready | PASS |
| Python→JS bridge test | Conditions and decisions change | Node runs original engine, actual decision statuses change | PASS |
| AppTest menu-state test | Audit survives menu changes | Data Audit, Reports, Decision Engine, Overview preserve created_at | PASS |
| Project save/reload in isolated temporary folder | Equal metadata/profile structure | Roundtrip equal | PASS |
| Browser file upload and iframe Guided/Expert interactions | Full real-browser flow | Not executed | NOT RUN |
| Browser sessionStorage restoration | Manual edits survive iframe remount | Implemented; browser behavior not yet tested | NOT RUN |
| Unknown and stale evidence guards | Block unverified and changed-data facts | Direct engine tests pass; full result-form workflow not tested | PARTIAL |
| All requested edge cases / broad prior JSON corpus | Full coverage | Representative automated cases only | NOT RUN |

AppTest seeds an in-memory CSV after parser validation; it does not claim to automate the OS file picker. Python tests cover regular/irregular time, gap/duplicate/reverse/missing, absent time, unknown numeric units, one row, empty/bad input, UTF-8/CP949, nonfinite/missing/constant/imbalanced labels, numeric conversion failures, original segment comparison, registry equality and archive hash. Some subcases share a test method; counts above are test methods rather than invented case totals.

Initial UI default-index and near-constant histogram tests failed, then were fixed and passed. No current failures in the recorded test run. Bare-mode AppTest prints a missing ScriptRunContext warning; tests pass.

## KAMP

Actual file hashes and numerical outputs are in KAMP_VALIDATION.json. No preset values were used as calculated results.

| File | Rows | Computed segments | Max samples | Median samples |
|---|---:|---:|---:|---:|
| press_data_normal.csv | 20000 | 600 | 50 | 37 |
| outlier_data.csv | 600 | 21 | 50 | 28 |
| preprocessed_data.csv | 20599 | 620 | 50 | 37 |
| 10_04_manifest_all.csv | 20599 | UNKNOWN (no timestamp) | UNKNOWN | UNKNOWN |

Preprocessed data reproduces approximately 10 Hz, maximum span 4.9 s, Nyquist 5 Hz, grid 0.2 Hz. Tiny deviations are floating-point arithmetic. Raw normal contains the original extra row/boundary, so its 600 segments must not be compared directly to preprocessed normal's 599. Original segment and preprocessing-column mismatch locations are recorded for review, not silently overwritten.

## Outstanding acceptance work

Full Guided/Expert interaction in browser, tab-state restoration, many historical JSON files, explicit evidence verification UI, strict early memory-bounded streaming parser, automatic multi-regime handling, explicit class-semantic mapping to normal_rows/abnormal_rows/normal_segments/abnormal_segments, and all requested boundary-case tests remain incomplete. These are not claimed as verified features. V2.2 is not marked stable. Browser validation was attempted through the available browser tool, which returned `The browser access host is unavailable`; this prevented real-browser acceptance.
