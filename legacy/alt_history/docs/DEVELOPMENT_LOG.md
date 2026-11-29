# Development log

## 009 — ALT-002 — 2026-11-29 — V2.2.5

- 목적: 공동/core, 기계맨/engineering·knowledge, 정통맨/data_engine·ML, 공동/tests·docs 담당 경계 반영.
- 이관: loader/audit/schema/semantics/dataset_registration/automatic_audit를 data_engine에 배치. safe_json은 core/serialization으로 분리. 기존 경로는 동일 함수 재노출만 유지.
- 파일 관리: 이관 전 소스 31개를 archive/v2.2.4에 해시와 보존. 루트 이관 스크립트 및 편집기/디스크 복구 사본 4개를 개별 이동하고 해시 대조. knowledge 및 원본 데이터는 그대로 유지.
- 담당 문서: 루트 AGENTS와 engineering/machine_learning 규칙, 담당 README, FILE_MANAGEMENT.md 작성. 미구현 분석은 계획으로만 관리.
- 초기 검증: 기존 전체 63건 통과, import 호환·원본 함수 AST·스냅샷/이동 해시·UI 의존성 경계·기준 경로 테스트 5건 통과. 최종 전체/실제 데이터 검증은 VALIDATION.md에 기록.
- 한계: 이번 작업은 구조 정리이며 공학/ML/전처리 알고리즘 추가 없음. 브라우저 파일 선택·AI 실호출은 이번 검증 범위 밖.

## 008 — ALT-002 — 2026-11-29 — V2.2.4

- 목적: 비효율적인 Data Audit 수동 절차를 등록 즉시 자동 감사/결과 검토 흐름으로 전환.
- 수정 파일: core/automatic_audit.py, app/audit_view.py, dashboard.py·semantic_controls.py·ai_index.py·reports.py, core/project_manager.py·index_interpretation.py, label provenance, 테스트 및 문서.
- 구현: 등록 후 기본 감사와 결과 이동, 메뉴 재사용, 부분 의미 갱신, 오류 시 마지막 결과 유지 및 반복 실패 방지, 저장/복원 실행 상태, 선택형 상세 그래프.
- 실제 검증: ai4i2020.csv 등록 후 자동 감사 1회, 화면 전환 시 실행 횟수/완료 시각 유지. 의미 확인 후 Mixed는 semantic_update만 수행. KAMP 4종의 행·Segment·fs·최대 span 회귀 통과. 원본 해시 불변, 외부 AI 호출 0회.
- 테스트: Python 전체 63건 PASS / 0 FAIL, Node 기존 자체검사 12건 및 추가 assertion PASS. UI 파일 선택만 대체하고 실제 등록/계산/화면 이동을 실행.
- 발생 문제/해결: 캐시 재사용 전 실제 원본 해시 대조 추가, 실패 설정에서 원래 설정 복구 시 실패 상태 해제, 시간 설정/AI 변경의 자동 갱신 검증.
- 한계: 라벨·센서 의미를 자동 확정하지 않음. 원본 미보관 상태로 설정을 바꾸면 재등록 필요. 실브라우저 파일 선택 및 AI 실호출은 미검증.

## 007 — ALT-002 — 2026-11-29 — V2.2.3

- 목적: 사용자 AI4I 최초 적용의 비시계열·컬럼 역할·라벨 감사 오류를 수정하고 가로 박스형 Workspace 적용.
- 수정 파일: analysis/data_quality/semantics.py 및 audit.py, core/dataset_registration.py·audit_bridge.py·index_interpretation.py·project_manager.py, legacy/audit_import.js·builder.py, app/dashboard.py·semantic_controls.py·reports.py, 테스트 및 문서.
- 구현: 일반 역할 후보/근거/확인 계층, Feature 제외 정책, 데이터 구조 8종, 정상/고장 의미 확인과 역할 출처, 라벨 중복/불일치 보고, 비시계열 row 경로, 표 중심 Markdown.
- 재현: 원래 audit.md 미발견. 변경 전 V2.2.2로 실제 CSV를 감사해 projects/validation/v2.2.2에 비교본 보관. Machine failure → Equipment ID, UDI/고장 플래그 → Numeric Signal, time_series → UNKNOWN 확인.
- 실제 결과: AI4I 10,000행/14열, Feature 후보 6개/연속 수치 5개, 고장 339행·정상 9,661행(의미 확인 조건), OR 불일치 27행·복수 플래그 24행. 원본 수정 없음.
- 회귀: KAMP 4개 파일의 해시·행·Segment·fs·구간 길이 대조 통과. AI4I는 합성 벤치마크이며 KAMP 실측 검증과 구분.
- 테스트: 최종 전체 **52건 PASS / 0 FAIL**, Node 자체검사 12건 및 추가 assertion 통과. 실제 AI4I AppTest의 무시간축 감사→메뉴 이동→라벨 신뢰성 확인→Mixed 계산 통과. HTTP 런타임 7개 메뉴 ready. VALIDATION.md에 명령과 결과 기록.
- 미검증: 브라우저 파일 선택·실제 AI 호출·임의 데이터의 의미 정확도. ML/DSP/대용량 기능 추가 없음.

## 006 — 개발 원칙 반영 — 2026-11-29 — V2.2.2 문서 갱신

- 목적: 사용자가 제시한 ALT Core Development Principles 10개 항목을 지속 적용할 개발 지침으로 등록.
- 수정 파일: AGENTS.md, ROADMAP.md, docs/DEVELOPMENT_LOG.md.
- 구현 내용: 원칙 원문을 AGENTS.md에 수록하고, 로드맵에 분석 필요 중심의 우선순위·실제 데이터 검증·실전 투입·인프라 범위 제한을 반영.
- 검증: 문서 내용 확인. 실행 코드 변경이 없어 테스트는 실행하지 않음.
- 다음 작업: 실제 제조데이터 분석 문제와 검증 데이터를 기준으로 선정.

## 005 — ALT-002 — 2026-11-29 — V2.2.2

- Purpose: user requested AI-authored JSON for arbitrary dataset index semantics, while analysis remains local.
- Files: core/index_interpretation.py, core/ai_index_client.py, app/ai_index.py, dashboard/reports/bridge/project persistence, tests/test_ai_index.py and test_ui.py, requirements, VERSION and docs.
- Implementation: source-scoped README/context → strict generated JSON → local verification → one repair if needed → apply roles/time settings → local audit/decision engine; export/import for external AI; undo and hashes; source text treated as data rather than instructions.
- Early validation: 37 Python methods passed, then new Streamlit AI generation → apply → audit → report flow passed with simulated transport. Fixed a session-state default warning uncovered in that flow. Final run recorded in VALIDATION.md.
- Limit: no API credentials/model were configured, so paid live inference NOT RUN. Default transmission excludes sample rows; explicit UI submission is required. No real manufacturing data sent externally during development.

## 004 — ALT-002 — 2026-11-29 — V2.2.1 format correction

- User report: modelo.CSV failed UTF-8 decoding at byte 14.
- Finding: actual file starts with OOXML ZIP signature and contains one Excel worksheet, despite CSV extension.
- Fix: detect ZIP/legacy XLS signatures before text decoding and show export instructions; add a separate extraction tool for the supplied single-sheet workbook.
- Output: modelo_converted.csv beside the source, UTF-8 BOM, 6,357 data rows and 33 columns. Original source hash preserved. Formula cached values extracted without recalculation; numeric Excel dates retained without assumed units.
- Validation: actual converted file successfully registered and audited. Python suite: 25 test methods PASS. Original workbook not modified. Automated browser selection of the converted file remains NOT RUN.

## 003 — ALT-002 — 2026-11-29 — V2.2.1

- Purpose: address user report that CSV registration could not proceed.
- Files: core/dataset_registration.py, app/dashboard.py, tests/test_registration.py, tests/test_ui.py, VERSION, README and change/validation logs.
- Findings: unconditional rerun erased registration errors and success notices; no inline next-step navigation; dataset selector did not deliberately select the new upload; duplicate reuploads could not restore raw bytes for saved profiles.
- Implementation: extract testable registration helper, queued dataset selection, persistent success notice, retain failed parse errors, reattach matching raw data, explicit navigation actions that apply edited roles before auditing.
- Validation: `python -m unittest discover -s tests -v`: 24 tests PASS, zero FAIL. AppTest verifies Data Manager → Data Audit → audit → Decision Engine buttons. Original-data changes: none.
- Limit: actual user browser state and upload picker were not inspected; the user's precise symptom remains unconfirmed.

## 001 — ALT-001 — 2026-11-29 — V2.1.0

- Purpose: preserve original assets and extract maintainable modules.
- Files: archive/v2.0.0/ALT.py, knowledge/*, legacy/*, core/registry_loader.py, ALT.py, tests/test_preservation.py, tests/engine.cjs.
- Implementation: AST literal extraction without importing original code; SHA-256 and Registry count record; lossless JSON extraction; separate rule overrides; scoped Dataset initialization; result-verification propagation guards.
- Validation: byte hash and semantic equality passed; 12 engine self-tests + 4 assertions and 2 Python tests passed.
- Problems/resolution: nullable applicability required defensive access. Browser regression pending.
- Next: build data audit atop preserved modules. Started after extraction/core tests; full browser acceptance remains outstanding, so this does not satisfy the requested fully verified V2.1 gate.

## 002 — ALT-002 — 2026-11-29 — V2.2.0

- Purpose: read-only CSV audit and actual legacy engine import.
- Files: app/dashboard.py, app/reports.py, analysis/data_quality/audit.py, core/audit_bridge.py, core/project_manager.py, core/analysis_runner.py, legacy/audit_import.js, config, requirements, tests and development docs.
- Implementation: project/dataset UI, roles, hashes, optional storage, time analysis and segments, quality/statistics, standard profile, report downloads, one-way scoped JS facts and module allow-list.
- Tests: final run 21 Python test methods and 12 JS self-tests plus scope/SPC/unknown/stale-evidence assertions passed; actual KAMP files examined; Streamlit health=ok and runtime status=ready.
- Problems/resolution: menu role index fixed; floating-point dt histogram fixed; pandas datetime resolution normalized before seconds conversion. Old standalone server started by this session stopped before new Streamlit server launch.
- Unresolved: acceptance gaps enumerated in VALIDATION.md. Tab-local manual engine restoration added after initial tests and requires browser verification.
- Next: complete acceptance gaps, then declare a stable release before ALT-003 advanced work.
