# ALT architecture

V2.2.5 establishes team-owned packages. Canonical loading, audit, semantics, registration and automatic workflow live in `data_engine/` (정통맨). `core/` remains shared project/contracts/AI/bridge code; common JSON serialization lives there. `engineering/` (기계맨) and `machine_learning/` (정통맨 주도) are reserved implementation packages with explicit Planned module lists, not new algorithms. `knowledge/` stays 기계맨 주도. `tests/`, `docs/`, `app/` and legacy engine coordination are shared. Old data paths forward to canonical implementations. See [FILE_MANAGEMENT.md](FILE_MANAGEMENT.md).

V2.2.4: `core/automatic_audit.py` owns per-Dataset audit state and input signatures; `app/audit_view.py` presents results first. Registration calls the same audit service as settings and AI-mapping updates. Menu reruns do not repeat calculations. Label/role metadata updates reuse numerical audit results; changes to source, columns or time/quality parameters rerun numerical checks. No background worker, database, API service or new framework is introduced. See [V2.2.4.md](V2.2.4.md).

V2.2.3: `analysis/data_quality/semantics.py` provides dataset-independent role proposals, eight observation-structure categories, label audit and provenance-aware Dataset-role resolution. UI controls only confirm semantics; numerical checks remain outside Streamlit. Audit Bridge uses row units for non-temporal structures, and original JS rules remain the single engineering decision engine. See [V2.2.3.md](V2.2.3.md).

V2.2.2 adds an interpretation boundary described in [AI_INDEX.md](AI_INDEX.md). AI Index produces and validates dataset-specific JSON before role/time mapping reaches Data Audit. It does not implement or execute analytical algorithms. README and interpreted facts are saved only through explicit project save; API credentials are excluded.

`ALT.py` is the single entry point. Streamlit calls app/dashboard.py. Direct Python invocation preserves the legacy localhost server and `--export-html` path.

core/registry_loader.py reads knowledge/registry.json without mutation. legacy/builder.py composes engine.js, dashboard.js, adapter.js and shell.html. Separate knowledge/rule_overrides.json changes only SPC applicability. The archived source and extracted JSON remain immutable reference assets.

data_engine/loader.py reads CSVs, audit.py returns standard JSON-safe Data Profiles, and automatic_audit.py manages Dataset-scoped execution/reuse. They contain no Streamlit code. app/dashboard.py manages project-scoped session data; explicit project save stores metadata and versioned profiles. Raw storage requires the checkbox. Files are never joined automatically.

core/audit_bridge.py filters exact Registry condition IDs. legacy/audit_import.js creates a separate Dataset/Signal/Unit, sets its data hash and imports computed facts through the original scope API. Method decisions are evaluated by the original JavaScript engine. No second Python decision engine exists.

AnalysisRunner offers an explicit module allow-list. No advanced modules are registered in V2.2. KAMP scripts are not executed or changed.

Data Profile schema: schema_version=1; app_version comes from VERSION. Null represents unknown or unavailable, never a guessed zero. Audit settings, hash, columns and time policy provide provenance.
