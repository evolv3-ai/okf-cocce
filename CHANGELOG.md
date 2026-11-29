# Changelog

## v0.2.0 - 2026-11-29

- COCCE is a Domain Profile of the knowledge/3.0 standard, in `knowledge/base/profile.md`, checked by okf-builder's `okf-lint` (DEC-0001). The bundle moved from `okf/` to `knowledge/`.
- Renamed: `status` of an Object, Integration or Connection is `operational_status`, and of an Event `event_status`; `timestamp` is `occurred_at`; a Connection lists `permissions`; `secret_ref` is `secret_refs`. An Event is a Knowledge Fragment. File names are kebab-case. `okf_cocce_version` is not used.
- Added after Unified.to's November 2026 API: `compute` as the reference category for infrastructure, object `states` and `valid_in_states`, `holds_secrets`, `is_secret`, `secrets_manager`, `incurs_cost` and `external_mappings` (DEC-0002).
- Agents, skills and memories are object types of `genai` (DEC-0003).
- Added `destructive` and `idempotent` on a Capability, for the hints of an MCP tool (DEC-0004).
- The validator checks what lint cannot: that identifiers name concepts, the naming grammar, file names, duplicates and states. It works on any bundle and the profile declares it.
- `spec/` is rewritten to explain the profile, and gains the action vocabulary. `spec/okf.md` points to Google's specification. Credit to Google and to Unified.to is restored.
- `examples/compute/` is a worked bundle. The five stub examples are removed.
- CI runs the tests and `okf-lint` from okf-builder at a pinned commit.

## v0.1 - 2026-06-15

- Published the initial canonical OKF-COCCE specification.
- Defined OKF as the base standard and COCCE as the operational layer.
- Added examples, repository OKF bundle, validator, tests, and CI workflow.
