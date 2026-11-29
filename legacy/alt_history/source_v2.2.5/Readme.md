# ALT Engineering System — V2.2.5

Manufacturing CSV quality audit and engineering decision support. Current development version: **2.2.5 / ALT-002**. Preserved baseline: archive/v2.0.0/ALT.py. Current workflow: [automatic audit](docs/V2.2.4.md). Team layout and ownership: [file management](docs/FILE_MANAGEMENT.md).

담당 구분: `core/` 공동, `engineering/` 기계맨, `data_engine/` 정통맨, `machine_learning/` 정통맨 주도, `knowledge/` 기계맨 주도, `tests/`·`docs/` 공동. 현재 데이터 로딩·감사·자동 감사 구현은 `data_engine/`에 있습니다. 공학/ML의 미구현 파일은 담당 README의 Planned 목록에 두고 실제 구현 시 추가합니다. 루트의 이관 기록과 복구 사본은 `archive/`로 정리했습니다. 실행은 기존처럼 `python -m streamlit run ALT.py`입니다.

**빠른 시작: Data Manager → CSV 선택 → 등록 및 자동 감사 → 결과 확인.** README·AI·시간 단위·라벨 의미를 먼저 입력하지 않아도 기본 감사가 완료됩니다. Data Audit는 결과 화면이며 확인이 필요한 항목만 수정하면 자동 반영합니다. 상세 그래프와 시간/Gap 설정은 필요할 때 펼칩니다. 메뉴 이동과 동일 파일 재등록은 결과를 재사용합니다.

Workspace is now a horizontal box selector at the top; project and Dataset controls remain in the left sidebar. Existing uploads should use **V2.2.3 자동 역할 후보로 갱신** before re-auditing. Data without a timestamp follows the tabular path. ID/target/auxiliary labels are excluded from input features. Markdown reports are table summaries; complete details remain downloadable as JSON.

## AI-generated index specification

Data Manager → register CSV → **README 연결 및 AI 인덱스 해석** → attach/paste README and connect it → enter an OpenAI API key and a Structured Outputs compatible model ID → inspect the request, choose whether to include five sample rows → select transmission checkbox → **OpenAI에 전송해 JSON 생성·검증·적용** → review the resulting mapping → **다음 단계: AI 명세로 Data Audit**.

The model generates a new JSON per dataset with its actual column names; there is no hard-coded manufacturing column list. ALT checks the schema, every column exactly once, source/readme hashes, quoted README evidence, numeric compatibility, units and label values before applying it. Invalid mappings receive at most one repair request; failed requests preserve the prior mapping. Unknown information is retained. AI cannot execute Python or decide engineering results.

No API key is saved in project files. Set `OPENAI_API_KEY` and `ALT_AI_MODEL` in the server environment or use the screen inputs. Only README and column/type summary are sent by default; five sample rows require the separate selection. Keys must not be pasted into this README or chat. Model API calls can incur charges, including one optional repair call.

Without an API connection: download **다른 AI에서 사용할 해석 요청**, give it to an AI, then import the AI-generated JSON in the same screen. This uses the same validator and application path. Project save/restore includes README, mapping, source hashes and mapping history; raw data remains opt-in. Rollback is available. README changes expire the mapping and audit profile. Timestamp selection/unit carry through to the internal audit; physical facts and label trust remain UNKNOWN.

Provider integration follows [OpenAI Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs). Live provider calls have not yet been executed because no API credentials/model were configured during development. Tests use a simulated model response and the real Streamlit workflow.

## Install and run

Open PowerShell in this folder:

```powershell
conda activate streamlitenv
python -m pip install -r requirements.txt
python -m streamlit run ALT.py --server.address 127.0.0.1
```

Open http://127.0.0.1:8501 in Chrome/Edge. Keep the terminal open. If 8501 is occupied, append `--server.port 8502` and open port 8502. Stop with Ctrl+C.

Overview → Data Manager: upload CSV, choose dataset role, review column roles → Data Audit: specify timestamp units and gap policy, run → Decision Engine: review audited conditions in original Guided/Expert interface → Reports: download JSON, CSV summary or Markdown. Save project metadata/profiles explicitly from the sidebar. Raw CSV saving is optional. Manual decision-engine state uses tab-local storage (browser verification pending); use its JSON Export button for permanent backup.

## Scope

180 methods, 259 conditions, 13 gates, nine domains and five presets preserved. CSV structure, missing/nonfinite/duplicate values, numeric conversion, descriptive statistics, time quality, sampling, gaps, segments and basic limits are computed without changing source data. Unknown physical facts remain unknown. Graph downsampling affects display only.

## Structure

`app/`: Streamlit views and reports; `core/`: registry, project storage, audit bridge, module allow-list; `knowledge/`: original registry and explicit rule changes; `legacy/`: original JavaScript UI and engine; `analysis/data_quality/`: audit; `tests/`: Python/Node regression and integration; `projects/`: ignored local user data; `archive/`: original source; `docs/`: design and validation.

Legacy commands remain: `python ALT.py` for original decision web view, `python ALT.py --export-html ALT_preview.html` for standalone original UI. CSV auditing requires Streamlit.

## Limits

No FFT/PSD/cycle/SPC/ML algorithms run in this release. No physical band, failure cause, cycle validity or label trust is inferred. Timestamp unit confirmation and manual boundary review are required; automatic regime-specific sampling is not implemented. Some requested acceptance scenarios and browser-level legacy interactions remain unverified. The file uploader accepts up to 50 MB; decoded-data checks apply after parsing, so parsing itself can briefly use more memory.

See [architecture](docs/ARCHITECTURE.md), [validation](docs/VALIDATION.md), [decisions](docs/DECISIONS.md), [development log](docs/DEVELOPMENT_LOG.md), [changelog](CHANGELOG.md), [roadmap](ROADMAP.md).


## 프로젝트 소개와 구조 구상 (저장 충돌에서 복구)

아래는 편집기에서 복구한 소개문과 구조 구상입니다. 분석 모듈 자동화 등 목표 기능과 현재 구현 상태는 위 Scope 및 Limits를 기준으로 구분합니다. 아래 폴더 구조는 제안안이며 현재 파일 목록을 의미하지 않습니다.

### ALT : 제조설비 데이터 분석 및 의사결정 지원 시스템

**개인 엔지니어링 프로젝트 | Python, Streamlit, SciPy, pandas, Git**

- 기계진동학, DSP, 통계적 품질관리 기반의 제조설비 데이터 분석 플랫폼 설계 및 개발
- 분석 방법론 180개 및 전제 조건 259개를 구조화한 규칙 기반 의사결정 시스템 구축
- 제조데이터 CSV 입력 기반 데이터 품질, 샘플링 주파수, 시간 단절 및 연속 구간 자동 분석
- 분석 전제 조건에 따른 방법론 선택 및 Python 분석 모듈 실행 자동화
- 복수 제조데이터 적용을 통한 분석 재사용성 및 결과 신뢰성 검증
- 모듈화, 버전관리 및 회귀 테스트를 통한 시스템 유지보수 체계 구축



### 제안 폴더 구조

```text
ALT/
│
├── ALT.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── app/                       # 사용자 인터페이스
│   ├── overview.py
│   ├── data_manager.py
│   ├── decision.py
│   ├── analysis.py
│   ├── knowledge.py
│   └── validation.py
│
├── core/                      # 핵심 판단 엔진
│   ├── rule_engine.py
│   ├── workflow_engine.py
│   ├── analysis_runner.py
│   ├── result_engine.py
│   └── project_manager.py
│
├── knowledge/                 # 전공지식 및 판단 규칙
│   ├── conditions.json
│   ├── mechanical_vibration.json
│   ├── dsp.json
│   ├── statistics.json
│   ├── sqc.json
│   ├── six_sigma.json
│   ├── machine_learning.json
│   └── workflows.json
│
├── analysis/                  # 실제 분석 알고리즘
│   ├── data_quality/
│   ├── preprocessing/
│   ├── mechanical_vibration/
│   ├── dsp/
│   ├── statistics/
│   ├── sqc/
│   ├── machine_learning/
│   └── kamp/
│
├── projects/                  # 프로젝트별 데이터 및 결과
│   ├── KAMP/
│   └── Project_Template/
│
├── tests/                     # 코드 검증
│
├── docs/                      # 시스템 문서
│
└── archive/                   # 이전 버전 보존
    ├── ALT_V1.2.1.md
    ├── ALT_V2.0.0.md
    └── ALT_V2.0.0.py

```
