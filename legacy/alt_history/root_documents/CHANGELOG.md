# Changelog

## [2.2.5] - 2026-11-29
### Development ID
- ALT-002 / Team-owned package organization
### Objective
- 사용자 제안 담당 구조에 맞춰 파일과 유지보수 경계를 정리.
### Added
- data_engine 패키지, engineering/machine_learning 담당 공간과 개발 규칙, 파일 관리 문서.
- 이관 전 Python 소스 31개와 SHA-256 manifest; 구 import 및 알고리즘 보존/계층 테스트.
### Changed
- 로더·감사·역할/라벨 해석·등록·자동 감사는 data_engine으로 이동. 공통 JSON 직렬화는 core로 분리.
- app/core/tests는 기준 경로 사용; 옛 analysis/data_quality 및 core 데이터 모듈은 얇은 호환 계층.
- 일회성 이관 스크립트와 README 복구 사본 4개를 archive로 이동; 전후 해시 기록.
- 검증 출력은 현재 버전별 경로에 저장해 과거 기록을 덮어쓰지 않도록 변경.
### Compatibility
- `python -m streamlit run ALT.py`, 기존 JSON/Registry, 구 import 경로 유지. 원본 데이터 수정 없음.
### Validation
- 전체 회귀와 실제 데이터 자동 감사 결과는 docs/VALIDATION.md에 기록.
### Known Issues
- engineering의 진동/FFT/PSD/Cycle/SPC와 machine_learning 기준 모델/평가는 Planned. 빈 알고리즘을 완성 기능으로 추가하지 않음.

## [2.2.4] - 2026-11-29
### Development ID
- ALT-002 / Automatic Data Audit Workflow
### Objective
- 수동 설정·감사 실행 절차를 없애고 CSV 등록 직후 결과를 제공.
### Added
- Dataset별 자동 감사 실행/재사용/실패 보존 상태, 입력 해시·설정·버전 기반 결과 검증.
- 결과 중심 Data Audit, 확인 필요 질문, 선택형 상세 그래프, 명시적인 전체 재실행.
- 라벨 의미/역할 변경은 기존 품질·통계·시간 결과를 재사용하는 부분 갱신.
### Changed
- 등록 및 자동 감사 후 결과 화면으로 이동. README·AI 연결 없이 기본 감사 가능.
- 기존/복원 Dataset도 필요한 경우 자동 감사. 저장 결과는 재분석 없이 복원 가능; 새 계산에는 원본 연결 필요.
- 검증된 AI 명세 적용·되돌리기 후 감사 자동 갱신. 원본 및 마지막 정상 결과 보존.
### Validation
- Python 63 test methods PASS, 기존 엔진 12 자체검사 및 추가 assertion PASS.
- 실제 AI4I + KAMP CSV 4종 자동 경로 통과; 원본 해시 불변. 자세한 내용은 VALIDATION.md.
### Known Issues
- 의미 미확인은 사용자 검토 필요. UI 파일 선택은 테스트에서 대체하며 외부 AI 실호출은 수행하지 않음.

## [2.2.3] - 2026-11-29
### Development ID
- ALT-002 / Data Audit Semantic Correction
### Objective
- AI4I 최초 적용에서 발견된 역할 오류와 비시계열 처리 문제 수정.
### Added
- 식별자·제품 ID·목표/보조 라벨 후보 및 근거·불확실성·사용자 확인 상태.
- 8종 데이터 구조 분류와 구조별 현재 실행/다음 검토/후속 구현 경로.
- Label Audit: 분포·불균형·고장 플래그 중복·전체/보조 불일치·누수 제외 목록.
- Dataset 사용자/자동/적용 역할 및 출처; 명시적인 의미·신뢰성 확인 후 Mixed 추론.
### Changed
- Workspace를 상단 박스형 가로 메뉴로 이동, 왼쪽 프로젝트/Dataset 사이드바 유지.
- Markdown 보고서를 핵심 결과와 표 중심으로 변경; 전체 상세는 JSON 내보내기로 유지.
- 시간축 없는 데이터는 행 단위로 판단 엔진에 전달하고 시간 분석은 적용 불가/정보 미확인을 구분.
### Fixed
- UDI 및 Product ID의 Feature 포함, Machine failure의 Equipment ID 오분류, 이진 고장 플래그의 연속 센서 취급.
- Timestamp를 명시적으로 없음으로 선택해도 후보 컬럼으로 되돌아가던 문제.
- 이전 시맨틱 판단 상태가 브라우저 저장에서 새 버전에 재사용되지 않도록 버전별 캐시 구분.
### Validation
- 실제 AI4I 재감사 및 KAMP CSV 4종 회귀 통과. 전체 실행 결과는 docs/VALIDATION.md.
### Compatibility
- 기존 Registry/Method/Condition ID 및 원본 데이터 보존. 이전 등록은 자동 후보 갱신 후 재감사 권장.
### Known Issues
- 역할 후보는 사용자 검토 필요. 원래 audit.md 미발견으로 동일 CSV의 수정 전 재현 결과를 사용.

## [2.2.2] - 2026-11-29
### Development ID
- ALT-002 / AI Index interpretation extension
### Added
- Dataset-specific README connection, AI-generated dynamic JSON contract, OpenAI Structured Outputs transport and single repair request.
- Local schema/column/hash/evidence/type validation; external-AI JSON request/import/export; mapping history/undo; explicit persistence and stale invalidation.
- AI Index screen; automatically pass timestamp/unit/roles into the internal audit and keep AI provenance in reports. No advanced analysis delegated to AI.
### Validation
- See docs/AI_INDEX.md and VALIDATION.md. Real OpenAI calls are NOT RUN without configured credentials/model.

## [2.2.1] - 2026-11-29
### Development ID
- ALT-002
### Objective
- Repair the CSV registration-to-audit workflow.
### Fixed
- Detect Excel/ZIP content with a misleading CSV extension and explain CSV UTF-8 export instead of showing a codec error.
- Registration selects the newly registered dataset on the following rerun; duplicate registration selects the existing dataset and restored metadata can reattach the same raw CSV.
- Failed parsing remains visible instead of being erased by an unconditional rerun; successful registration shows a notice after rerun.
- Added explicit next-step buttons from column-role confirmation to Data Audit and from completed audit to Decision Engine / Reports.
### Validation
- 24 Python test methods passed, including registration and next-step button flow using Streamlit AppTest. Browser file-picker automation remains unverified.

## [2.1.0] - 2026-11-29
### Development ID
- ALT-001
### Objective
- Lossless modular extraction of the original ALT.
### Added
- Byte-identical archive, source hash and registry counts; modular registry loader and legacy builder.
### Changed
- One entry point supports Streamlit, legacy HTTP and HTML export.
### Fixed
- SPC detect applicability (eight methods/families), new Dataset preset masking, unverified result propagation guard.
### Validation
- 12 engine self-tests, 4 extra assertions and 2 Python preservation/build tests passed at checkpoint.
### Known Issues
- Guided/Expert browser regression and verification workflow remain pending. Checkpoint is not fully verified stable.
### Compatibility
- Original JSON schema and Registry preserved. Historical unverified result facts are no longer trusted.
### Next Development
- ALT-002 data audit.

## [2.2.0] - 2026-11-29
### Development ID
- ALT-002
### Objective
- CSV initial quality audit and explicit legacy-engine bridge.
### Added
- Six-menu dashboard; project/dataset isolation; optional raw persistence; role overrides; read-only audit; time/segment statistics; basic analysis limits; report downloads; registered-module interface.
### Changed
- VERSION is the application version source; Registry schema/version retained independently.
### Fixed
- Datetime resolution normalization; near-identical dt histogram; menu default index caught by tests.
### Validation
- See docs/VALIDATION.md and KAMP_VALIDATION.json for actual results and outstanding checks.
### Known Issues
- Manual iframe edits need explicit JSON export. Automated browser upload and full legacy Guided/Expert regression remain pending. Multi-regime time axes need manual boundary review.
### Compatibility
- Legacy HTTP/HTML commands retained; CSV workflow uses Streamlit.
### Next Development
- Finish acceptance gaps before declaring stable; then ALT-003 Baseline & EDA.
