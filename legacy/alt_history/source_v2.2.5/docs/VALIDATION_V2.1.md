# ALT-001 validation — 2026-11-29

Source archive is byte-identical, SHA-256 in knowledge/source_info.json. Python 3.11.18, Streamlit 1.67.0, Node 26.13.1. Git root exists; ALT was untracked. No user files reverted or committed.

Executed `node tests/engine.cjs`: 12 legacy self-tests and 4 assertions PASS. Includes reference integrity, number validation, blocked prerequisites, JSON roundtrip, method scopes, new Dataset UNKNOWN initialization. `node --check` on engine/dashboard/adapter PASS before rule changes; repeat in final validation.

Registry extraction retains 180 methods, 259 conditions, 13 gates, 9 domains, 5 presets. SPC applicability changes are separate in rule_overrides.json; capability methods remain untouched. Original requirements remain in force.

Unverified result claims are blocked by explicit verificationStatus and recorded applicability. Historical records without explicit verification remain unusable as evidence. Data signatures continue to invalidate changed inputs. Automated verification of user-supplied evidence is not implemented.

Guided/Expert browser interaction: NOT RUN at this checkpoint. V2.1 is a refactoring checkpoint, not a fully verified stable release. V2.2 can build on the extracted assets; outstanding browser validation remains tracked.
