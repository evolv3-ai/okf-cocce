---
type: Decision
title: "DEC-0001: COCCE is a Domain Profile on the knowledge/3.0 standard"
description: COCCE is declared as a Domain Profile in knowledge/base/profile.md and checked by okf-lint; it takes its types and fields from the 1.0 draft, renames the three keys that collide with the standard, keeps events as Knowledge Fragments and writes each identifier's file name in kebab-case.
tags: [decision, cocce, profile]
status: draft
decision_id: DEC-0001
decision_status: accepted
supersedes:
superseded_by:
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:00:00Z }
sources:
  - { id: acceptance, resource: /fragments/2026-11-29-dec-0001-accepted.md, title: "Fragment: the owner accepts DEC-0001" }
  - { id: cocce-spec, resource: https://github.com/evolv3-ai/okf-cocce/blob/main/spec/cocce.md, title: "COCCE v0.1" }
  - { id: conformance, resource: https://github.com/evolv3-ai/okf-cocce/blob/main/spec/conformance.md, title: "OKF-COCCE v0.1 conformance" }
  - { id: source-documents, resource: /base/references/source-documents.md, title: "Source documents" }
  - { id: standard, resource: https://github.com/jisequilla/j3r3-okf-builder/blob/main/standard/OKF-STANDARD.md, title: "OKF standard, profile knowledge/3.0" }
---

# Context

The published v0.1 names ten concept types and leaves their fields undefined[^cocce-spec]; the fields its own bundle uses come from the 1.0 draft it was derived from[^source-documents]. Its validator checks the shape of this repository and the required fields of three types[^conformance]. The knowledge/3.0 standard lets a bundle declare its types, fields and rules in a Domain Profile that `okf-lint` enforces on any bundle[^standard]. The draft's examples fail that lint unchanged, for three keys.

**Worked example.**

- Before: `okf/connections/github.md` carries `status: available`, and lint reports `BAD_STATUS`, since `status` is the document's lifecycle (`draft`, `stable`, `deprecated`).
- After: `base/connections/github-repository.md` carries `operational_status: available` and `status: draft`, and lint checks `operational_status` against the profile's seven values.

# Decision

1. **COCCE is a Domain Profile.** Its types, fields, allowed values, families and rules are declared in [`base/profile.md`](/base/profile.md), on OKF v0.2 and the knowledge/3.0 profile, and `okf-lint` is the check.
2. **The 1.0 draft is the source of the vocabulary.** The profile takes each type's required and recommended fields and their allowed values from the draft, not from the published v0.1.
3. **Three keys change, because the standard already defines them.**
   - `status` keeps the standard's meaning. The draft's `status` of an Object, Integration or Connection is `operational_status`, and that of an Event is `event_status`.
   - `generated` is the standard's `{ by, at }`. The draft's `generated`, `canonical`, `source_file` and `source_hash` are not declared; a concept derived from another file names it in `sources`.
   - `timestamp` is not used. An Event's time is `occurred_at`; any other concept's is `generated.at`.
4. **An Event is a Knowledge Fragment.** It lives in `fragments/`, is named `YYYY-MM-DD-slug.md` and is immutable after capture. The draft's `actor` is the fragment's `participants`.
5. **Identifiers keep the draft's grammar, and file names are kebab-case.** `object_type` is `<category>_<object>` and `capability` is `<category>_<object>_<action>`; the file of an identifier is that identifier with each underscore written as a hyphen (`spec_validator_run` in `spec-validator-run.md`).
6. **Concepts refer to each other by identifier, and to policies and documents by bundle path.** `objects`, `capabilities`, `permissions` and `allowed_connections` are lists of identifiers; `policies`, `docs` and `related` are bundle paths.
7. **No concept carries a version key.** `okf_extension` and `okf_cocce_version` are not declared: the profile in force says which COCCE the bundle follows.
8. **The bundle is `knowledge/`.** `okf/` stays until its concepts are confirmed ported, then is removed.

# Alternatives considered

| Alternative | Pros | Cons | Reason rejected |
|---|---|---|---|
| Keep the repository's own validator and the `okf/` layout | Nothing moves | The validator checks this repository's shape and three types, and no other bundle can use it | A profile is checked by a linter that works on any bundle |
| Add the COCCE types to okf-builder's built-in profile | No profile file per bundle | Every bundle would carry COCCE types, and the built-in profile changes only with the standard | COCCE is optional, so it is a layer |
| Keep `status` for operational state | The draft's name | `BAD_STATUS` is an error of the OKF-profile check, which a Domain Profile cannot change | Two new names cost less than failing lint |
| Events under `base/events/YYYY/MM/DD/`, as the draft lays them out | The draft's layout; no distillation ledger per event | `base/` states the current state, and the record layer is already immutable and dated | An event is a record of what happened |
| File names equal to identifiers (`spec_validator_run.md`) | The draft's rule; no translation | `NAME_KEBAB` on every capability and object type | The mapping is mechanical |

# Consequences

- Positive: one linter checks the fields of all seven COCCE types in any bundle that declares the profile; secrets are checked in every bundle file; an event that teaches something is distilled into `base/` like any fragment.
- Negative / accepted debt: three field names differ from the draft, so a bundle written to the draft is renamed before it passes; each event carries a one-row distillation ledger; lint does not check that an identifier names an existing concept.
- Follow-up actions: rewrite `tools/validate-okf-cocce.py` to check identifier references and the naming grammar, and declare it under the profile's `validator`; write the concepts that identifiers already name and no file defines; update `spec/`, `AGENTS.md` and the CI workflow to the new layout; remove `okf/`.

# Related

* [COCCE Domain Profile](/base/profile.md)
* [Source documents](/base/references/source-documents.md)
* [Validation policy](/base/policies/validation.md)

[^cocce-spec]: COCCE v0.1, `spec/cocce.md`.
[^conformance]: OKF-COCCE v0.1 conformance, and `tools/validate-okf-cocce.py`.
[^source-documents]: Source documents, Summary.
[^standard]: OKF standard, §4.1 and §7.
