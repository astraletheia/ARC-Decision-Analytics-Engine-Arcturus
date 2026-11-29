# Engineering decisions

1. Preserve original knowledge exactly; track SPC rule fixes as an override diff. Eight SPC method/family applicability rules add detect/diagnose; Cp/Cpk/Pp/Ppk remain unchanged.
2. New datasets mask all nonshared preset inputs. Only project_name, asset, goal, target_metric and objective inherit. New unit facts are imported explicitly to avoid shadowing by UNKNOWN unit overrides.
3. User-entered result records remain unverified, including older records without verificationStatus. They can be recorded but cannot propagate facts. Dataset version and dependency signatures retain stale detection. A dedicated verification workflow remains future work.
4. Initial bridge is one-way Python to JavaScript. New audit contexts preserve prior manual contexts. Tab-local sessionStorage saves manual engine state, keyed by project, dataset, input hash and audit settings; browser verification is pending. Use the JSON export button for permanent storage and as fallback if browser storage is unavailable.
5. Original time order is preserved. Split at gap, duplicate, reverse, missing timestamp, equipment changes and selected boundaries. Invalid timestamps are not counted as valid segments. No automatic correction, sorting, interpolation or deletion.
6. Gap 1.5× positive median and jitter 5% are configurable exploration defaults, not standards. Multiple regimes are flagged; no automatic regime-specific inference is claimed.
7. Timestamp span=(last-first); DFT record=N/fs, grid=fs/N. Stored fs is not acquisition fs. Sensor units, anti-aliasing and physical bandwidth remain unknown.
8. Saved profiles restore without raw data; raw data is opt-in. Reanalysis requires reupload. Snapshot metadata is overwritten atomically; audit profiles use unique run IDs.
9. No remote Git operations, external API, database or new analysis framework. Existing scripts refactor.py and upgrade_v21.py are one-time migration records, not runtime tasks.
