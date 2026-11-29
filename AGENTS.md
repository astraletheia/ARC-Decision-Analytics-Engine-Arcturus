# ARC development rules

현재 개인 주도 개발이다. 아래 담당 표는 협업 시 검토할 제안이며 확정된 공동 개발 체계가 아니다. 코드 버전은 0.2.0이며 다음 개발 단계는 v0.2.1 Engine Independence다.

## 담당 영역과 파일 관리

| 경로 | 담당 | 책임 |
|---|---|---|
| ARC.py | 공동 | 단일 실행 진입점 |
| core/ | 공동 관리 | 프로젝트·상태·공통 계약·AI 연결·판단 엔진 연동 |
| engineering/ | 기계맨 | 진동·FFT·PSD·Cycle·SPC 등 공학 분석 |
| data_engine/ | 정통맨 | 로더·감사·구조/라벨 해석·등록·자동 감사·향후 전처리 |
| machine_learning/ | 정통맨 주도 | 향후 기준 모델·분할·학습/평가 검증 |
| knowledge/ | 기계맨 주도 | 공학 지식 Registry와 판단 규칙 |
| tests/, docs/ | 공동 | 회귀검증·실제 데이터 검증·개발 기록 |
| app/ | 공동 | Streamlit 화면; 계산 알고리즘 포함 금지 |
| legacy/ | 공동 | 보존된 JavaScript 판단 엔진·기존 UI 연결 |

- 새 데이터 처리 코드는 data_engine/에 작성한다. analysis/data_quality/ 및 core/의 옛 데이터 모듈은 import 호환용이므로 기능을 추가하지 않는다.
- 같은 알고리즘을 두 담당 폴더에 복제하지 않는다. 공학 전제·판단 규칙과 데이터 처리·학습 코드를 구분한다.
- 공동 파일이나 입출력 계약을 바꾸면 영향받는 모듈과 테스트·문서를 함께 갱신한다. 기존 사용자 변경사항은 보존한다.
- 미구현 분석의 빈 함수나 가짜 결과를 완성 기능으로 추가하지 않는다. 파일은 실제 구현할 때 생성하고 담당 README의 계획을 갱신한다.
- 루트에는 진입점·설정·핵심 문서를 유지한다. 일회성 이관 기록은 legacy/alt_history/archive/migrations/, 복구 사본은 legacy/alt_history/archive/editor_recovery/에 보관한다.
- 상세 배치와 호환 정책은 docs/FILE_MANAGEMENT.md를 따른다.

## ARC Core Development Principles

1. ARC는 목적이 아닌 수단이다.
2. 공학적 분석 능력을 최우선으로 개발한다.
3. 기능 추가는 실제 제조데이터의 분석 필요성을 기반으로 결정한다.
4. 제한된 시간 내에 분석 효율과 결과 신뢰성을 극대화한다.
5. 분석 방법론의 수량보다 실제 활용성과 검증 수준을 중시한다.
6. 과도한 시스템 최적화 및 인프라 개발은 지양한다.
7. 대용량 데이터 엔지니어링은 별도의 협업 과제로 보류한다.
8. 모든 주요 기능은 실제 제조데이터를 통해 검증한다.
9. 시스템의 완성보다 실전 투입을 우선한다.
10. 경진대회 및 실무에서 발견된 문제를 기반으로 ARC를 지속적으로 개선한다.

## Development Strategy — Engine First, Validation Driven

- UI 개발보다 독립 분석 엔진, 공학 지식, 판단 정확성, 실데이터 실증 및 성능 향상을 우선한다.
- Streamlit은 기존 기능의 보조 검토 인터페이스로 유지한다.
- 신규 GUI, UI 전면 재설계 및 사용자 인터페이스 고도화는 HOLD 상태다.
- 핵심 엔진 기능은 UI 없이 Python API 또는 독립 CLI로 실행 가능하고 검증 가능해야 한다.
- 실증 증거 없이 공학적 판단 또는 고장 원인을 완료 기능으로 표시하지 않는다.

## practice_data / LAW 원시 데이터

- `practice_data/`는 본격 실증을 위한 LAW 원시 데이터이다.
- 원본 CSV를 수정, 재작성, 재등록하거나 간접적으로 변경하지 않는다.
- 실증 전 원본 해시와 메타데이터를 기록하고 Working 사본에서만 계산한다.
- KAMP 및 AI4I 원시 데이터는 이 경계 안에서 유지한다.

신규 작업은 실제 분석 문제, 기대하는 효율·신뢰성 개선, 검증할 제조데이터를 먼저 명시한다. 단위 테스트와 모의 응답 검증은 실제 제조데이터 검증을 대체하지 않는다. 실전 투입 시 미검증 범위와 결과의 한계를 명시한다. 로드맵 버전 순서는 실제 분석 필요에 따라 조정할 수 있으며, 시스템 완성을 위한 선행 개발을 필수 조건으로 삼지 않는다.

## Implementation constraints

- Never modify original manufacturing data or Obsidian Properties / Frontmatter.
- Preserve existing features; avoid unnecessary full rewrites. Archive before migration.
- Manage code by feature. Never hard-code machine-specific absolute paths.
- Separate Streamlit UI, analysis algorithms, and decision rules.
- UNKNOWN is not fulfilled. Keep result recording, execution, verification and evidence eligibility distinct.
- Separate calculated results from physical interpretation. Never invent unsupported thresholds.
- Isolate projects, datasets and state. Record provenance, input hashes and application versions.
- Prevent data leakage; preserve train/calibration/validation/test distinctions.
- Write tests for major features and update related documentation.
- Report failing tests and unverified behavior explicitly; never mark unverified releases stable.
- No external data transmission without user authorization.
- Run only explicitly registered analysis modules, never arbitrary Python files.
- Never upload real manufacturing data or secrets to public repositories.
- Do not modify original KAMP analysis scripts during infrastructure work.
- No destructive Git operations or remote push without authorization.

## ARC v0.0.1 scope

- Follow docs/PROJECT_DEFINITION.md, ROADMAP.md and docs/STATUS.md. Distinguish planned, implemented, computed and validated states.
- The milestone is Audit → approved preprocessing → core EDA → evidence → analysis routing. Do not mark the full milestone complete from inherited regression tests.
- Preserve legacy/alt_history bytes and manifests; old names and versions there are provenance, not active application identity.
- No full ML, advanced DSP or large-scale infrastructure expansion without an actual analysis need.

## Current phase: Data Inspection & Attribute Management

- Preserve Raw; filtering/sorting are read-only View operations. Modify Working only through preview + explicit approval transactions.
- Preserve stable source record/column IDs across filtering, deletion and rename. Re-audit after edits and mark old EDA/Decision/Evidence stale.
- Use core/attributes.py as the shared claim/provenance contract. Imported trust is not reviewed truth. Keep conflicts and UNKNOWN; never promote AI claims automatically.
- Keep ranges, specification limits, control limits, stored cadence and sensor acquisition specifications separate.
- Persist Working, attributes and history per project/dataset. No new internal LLM API, P1 expansion or version changes for this phase.
