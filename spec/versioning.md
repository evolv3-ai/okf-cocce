# Versioning

## How COCCE changes

- A bundle follows the COCCE Domain Profile it holds at `base/profile.md`. No concept carries a version key.
- A change to the profile is a decision under [`knowledge/base/decisions/`](../knowledge/base/decisions/index.md). An accepted decision is never edited: a later decision supersedes it or builds on it.
- An addition (a type, an optional field, a rule at warning level, an action) keeps existing bundles passing. A rename, a newly required field or a rule at error level can make a bundle fail lint, and its decision says so.
- A release of this repository is a tag. [CHANGELOG.md](../CHANGELOG.md) lists what each one changed. The current version is 0.2.0.

## What changed since v0.1

v0.1 is the first commit of this repository, of June 2026. A bundle written to it, or to the 1.0 draft it was cut from, changes as follows.

| v0.1 or the draft | Now | Decision |
|---|---|---|
| The bundle is `okf/` | The bundle is `knowledge/`, with concepts under `base/` and events under `fragments/` | DEC-0001 |
| `status: available` on an Object, Integration or Connection | `operational_status`; `status` is the document's lifecycle (`draft`, `stable`, `deprecated`) | DEC-0001 |
| `status` of an Event | `event_status` | DEC-0001 |
| `timestamp` | `occurred_at` on an Event, `generated.at` elsewhere | DEC-0001 |
| `okf_cocce_version`, `okf_extension` | Not used | DEC-0001 |
| `capabilities` on a Connection | `permissions` | DEC-0001 |
| `secret_ref` | `secret_refs`, a map of names to references | DEC-0001 |
| Events under `events/` | Knowledge Fragments of type `Event`, in `fragments/`, named `YYYY-MM-DD-slug.md` | DEC-0001 |
| File named as the identifier (`repo_pull_request_create.md`) | Kebab-case (`repo-pull-request-create.md`) | DEC-0001 |
| `infra_server`, `infra_deployment` | The `compute_*` object types | DEC-0002 |
| `agent` and `skill` categories | `genai_agent`, `genai_skill`, `genai_memory` | DEC-0003 |
| Checked by this repository's own validator | Checked by `okf-lint` with the profile, and by the validator for what lint cannot check | DEC-0001 |

New since v0.1: object `states` and `valid_in_states`, `holds_secrets` and `is_secret`, `secrets_manager`, `incurs_cost`, `external_mappings` (DEC-0002), and `destructive` and `idempotent` (DEC-0004).
