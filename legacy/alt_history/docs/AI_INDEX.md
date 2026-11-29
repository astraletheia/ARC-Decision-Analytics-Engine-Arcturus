# AI index interpretation contract — ALT 2.2.2

The AI boundary is interpretation only: source column, role, quantity, unit, README quotation, label meanings, primary timestamp and documented time unit, record kind and unresolved questions. The AI does not calculate sampling, segment boundaries, statistics or engineering applicability. Analysis stays in analysis/data_quality; decisions stay in the original JS engine.

## Files and contracts

- core/index_interpretation.py: dynamic strict JSON schema, source context, local validator, atomic application and rollback.
- core/ai_index_client.py: Responses API HTTPS request with `text.format` JSON schema, `strict: true`, `store: false`; refusal/incomplete handling; one bounded semantic repair.
- app/ai_index.py: dataset-specific README, payload preview, credentials and opt-in submission, external-AI JSON import/export, applied mapping and history.
- app/dashboard.py: timestamp/unit defaults from validated specification; includes source metadata in audit configuration/cache key and report; manual changes expire AI applicability.
- core/project_manager.py: explicit persistence of README/index_spec/history; credentials excluded by field allow-list.

Every generated specification must match current source_sha256 and readme_sha256 and cover all actual columns once. Duplicated keys, NaN/Infinity, unknown columns, missing columns and additional output fields are rejected. README quotes must occur verbatim. Units require a quote containing that unit. Numeric Signals must actually convert to numbers. Numeric IDs are interpreted by AI but still presented for review; no claim of semantic truth is made merely because the structure validates.

`validated_mapping` means locally validated structure and references, not independently verified semantics or physical measurements. Matching a quote cannot prove that the model interpreted the quote correctly. User review and undo remain available. Physical bandwidth, actual acquisition frequency, waveform, cycle validity and label trust are never generated into engine facts by this module.

Production-order/event data is distinguished from continuous waveforms. When mapped to production_records/events, the audit bridge sets time_series=NO and labels timestamp intervals as record intervals. Irregular production records must not be treated as a sampled sensor just because they have dates. Unknown record kind remains UNKNOWN in the decision engine.

## Inputs and limits

README <=256 KB decoded file and <=40,000 characters. CSV retains existing 50 MB/decoded-size limits. Entire CSV never enters the AI request; default is column names/types and row count, plus README and hashes. Optional sample is five rows only. Responses are size-limited. Network only goes to api.openai.com; credentials are not forwarded to redirects. No API call occurs from menu switching, audit reruns or project restore.

Official protocol source: https://developers.openai.com/api/docs/guides/structured-outputs (consulted 2026-11-29). Client uses standard-library HTTP; jsonschema is the only newly explicit dependency (already available as 4.26.0 in the environment).

## Validation limits

Transport/provider tests simulate responses. A real paid model call, browser file selection, semantic accuracy across arbitrary datasets, and complete human review workflows require further acceptance testing. No live-model success is claimed. The requested software path is implemented and can be connected from the UI using user credentials/model ID.
