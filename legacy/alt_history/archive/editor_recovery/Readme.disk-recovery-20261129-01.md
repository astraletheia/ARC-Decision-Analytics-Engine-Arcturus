# ALT Engineering System — V2.2.2

Manufacturing CSV quality audit and engineering decision support. Current development version: **2.2.2 / ALT-002**. A fully verified stable V2.1/V2.2 release has not yet been declared. Preserved baseline: archive/v2.0.0/ALT.py.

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
