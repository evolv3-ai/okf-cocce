---
type: Decision
title: "DEC-0002: COCCE follows Unified.to's November 2026 API with compute as its reference category, object states, secret-holding objects, cost and mappings"
description: The COCCE model stays as it is and does not mirror Unified.to's catalogue; compute becomes the reference category for infrastructure, and the profile gains fields for object states, objects that hold secrets, the secrets manager of a connection, cost and the Unified.to identifier a concept maps to.
tags: [decision, cocce, profile, unified, compute]
status: draft
decision_id: DEC-0002
decision_status: accepted
supersedes:
superseded_by:
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:50:00Z }
sources:
  - { id: acceptance, resource: /fragments/2026-11-29-dec-0002-accepted.md, title: "Fragment: the owner accepts DEC-0002" }
  - { id: fragment, resource: /fragments/2026-11-29-unified-api-drift.md, title: "Fragment: Unified.to API drift since the June 2026 analysis" }
  - { id: compute, resource: /base/references/unified-compute.md, title: "Unified.to Compute & Hosting data model" }
  - { id: dec-0001, resource: /base/decisions/DEC-0001-cocce-as-a-domain-profile.md, title: "DEC-0001: COCCE is a Domain Profile on the knowledge/3.0 standard" }
---

# Context

COCCE took its model from Unified.to's API as it stood in June 2026. By 2026-11-29 that API had grown from 283 paths and 30 categories to 542 paths and 44 categories[^fragment]. Its grammar is unchanged, and most of the growth is business verticals. One new category, `compute`, covers the infrastructure an agent operates, and its data model carries state, secrets and cost, for which the profile of [DEC-0001](/base/decisions/DEC-0001-cocce-as-a-domain-profile.md) has no field[^compute].

**Worked example.**

- Before: a bundle describes a GPU instance with the draft's `infra_server` and a capability `infra_server_stop`. Nothing says that stopping is valid only while the instance runs, or that creating one spends money.
- After: the object type `compute_instance` lists `states: [provisioning, running, stopped, terminated]`; `compute_instance_stop` carries `valid_in_states: [running]`; `compute_instance_create` carries `incurs_cost: true` and `requires_approval: true`.

# Decision

1. **The model does not change.** Category, object, capability, connection and event stay, with the identifier grammar of DEC-0001.
2. **COCCE does not mirror Unified.to's catalogue.** A bundle declares the categories it works in; the fourteen categories Unified.to added need no change to the profile.
3. **`compute` is the reference category for infrastructure.** Its twelve object types, `compute_instance` to `compute_envvar`, are those of [Unified.to's data model](/base/references/unified-compute.md) and replace the draft's `infra_server` and `infra_deployment` examples.
4. **An object type names its states, and a capability the states it is valid in.** `ObjectType.states` lists the states; `Capability.valid_in_states` lists those in which the action may be performed. An object's present state is read through the connection when the agent acts and is never stored in the bundle.
5. **`start`, `stop` and `terminate` join the action vocabulary.**
6. **A concept says when its object holds a secret.** `ObjectType.holds_secrets` marks a type whose objects carry secret material; `Object.is_secret` marks one object that does. Such a concept holds a reference and never the value, and a capability that reads the value is `access: secret`.
7. **A connection names its secrets manager.** `Connection.secrets_manager` is the integration that keeps the connection's secrets, and each value of `secret_refs` is a key in it.
8. **A capability says when it spends money.** `Capability.incurs_cost` is `true`, `false` or `unknown`; one that is `true` states `requires_approval`.
9. **A concept may name its Unified.to counterpart.** `external_mappings.unified` on a Category, ObjectType, Capability or Integration holds the Unified.to category, object type, permission or integration it corresponds to.
10. **A connection records why it was last unhealthy.** `Connection.last_unhealthy_code` holds the code; `environment` stays free text, with `local`, `development`, `preview` and `production` as the usual values.

# Alternatives considered

| Alternative | Pros | Cons | Reason rejected |
|---|---|---|---|
| Mirror all 44 Unified.to categories as COCCE categories | One shared catalogue | Most are business verticals no agent in a repository operates, and the list has grown by half in five months | Categories stay each bundle's to declare |
| `allowed_actions` on each Object, as Unified.to returns it | The provider's own shape | A bundle is edited by hand and by pull request, so a stored state is stale by the next action | The type's states are knowledge; the present state is read live |
| Keep the draft's `infra` examples | No rename for bundles written to the draft | No shared names with the sixteen providers Unified.to already normalizes | One vocabulary for infrastructure |
| `action` as a fixed list | Lint would catch a misspelt action | The draft lets a bundle add an action it documents | The vocabulary is a recommendation |
| Keep `secret_refs` alone | Nothing to add | A reference without its manager cannot be resolved by an agent that did not write it | The manager is named once per connection |

# Consequences

- Positive: an agent can tell from the bundle which actions are valid in which state, which objects hold secrets and which actions spend money; a compute bundle uses the same object names as sixteen providers; a concept can be traced to its Unified.to counterpart.
- Negative / accepted debt: a bundle written with `infra_*` identifiers is renamed to `compute_*`; lint does not check that a capability's `valid_in_states` are states of its object type; `spec/` still describes v0.1.
- Follow-up actions: write a compute example bundle; give the action vocabulary a home in `spec/`; have the validator check `valid_in_states` against `states`; answer the two questions below.

# Related

* [COCCE Domain Profile](/base/profile.md)
* [Unified.to Compute & Hosting data model](/base/references/unified-compute.md)
* [Should the agent and skill categories follow Unified.to's genai objects?](/base/questions/agent-and-skill-category-names.md)
* [What do Unified.to's MCP server, Agent Skills and UTCP change for COCCE?](/base/questions/unified-mcp-agent-skills-utcp.md)
* [DEC-0001](/base/decisions/DEC-0001-cocce-as-a-domain-profile.md)

[^fragment]: Unified.to API drift since the June 2026 analysis, Size of the API and Categories.
[^compute]: Unified.to Compute & Hosting data model, Key points.
