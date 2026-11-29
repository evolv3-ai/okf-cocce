---
type: Decision
title: "DEC-0004: A capability says when it is destructive and when it is idempotent"
description: The profile gains Capability.destructive and Capability.idempotent, matching two of the four MCP tool hints Unified.to sets on every tool, and a rule that a destructive capability states whether it needs approval; nothing else in COCCE changes for Unified.to's MCP server, Agent Skills and UTCP.
tags: [decision, cocce, profile, unified, mcp]
status: draft
decision_id: DEC-0004
decision_status: accepted
supersedes:
superseded_by:
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:09:34Z }
sources:
  - { id: answers, resource: /fragments/2026-11-29-open-items-answers.md, title: "Fragment: the owner answers six questions on the open items of the port" }
  - { id: question, resource: /base/questions/unified-mcp-agent-skills-utcp.md, title: "What do Unified.to's MCP server, Agent Skills and UTCP change for COCCE?" }
  - { id: surfaces, resource: /base/references/unified-agent-surfaces.md, title: "Unified.to MCP server, Agent Skills and UTCP" }
  - { id: dec-0002, resource: /base/decisions/DEC-0002-follow-unified-api-drift.md, title: "DEC-0002: COCCE follows Unified.to's November 2026 API" }
---

# Context

COCCE maps an MCP tool to a capability and an MCP call to an event[^question]. Unified.to's MCP server sets four hints on every tool: read-only, destructive, idempotent and open-world. MCP clients read them to decide when to ask a person before a call[^surfaces]. A capability carries `mutates_state`, which matches the read-only hint. The fields [DEC-0002](/base/decisions/DEC-0002-follow-unified-api-drift.md) added cover states, secrets and cost, and none covers the other three hints[^dec-0002]. Tool names, permissions, events and Agent Skills map onto concepts and fields the profile already has[^surfaces]. The owner chose to add fields for the destructive and idempotent hints[^answers].

**Worked example.**

- Before: `compute_instance_start` and `compute_instance_terminate` both carry `mutates_state: true`. Nothing says that a terminated instance cannot be brought back, or that starting a running instance again is harmless.
- After: `compute_instance_terminate` carries `destructive: true`, `idempotent: true` and `requires_approval: true`. `compute_instance_start` carries `destructive: false` and `idempotent: true`.

# Decision

1. **A capability says when its effect is hard to reverse.** `Capability.destructive` is `true`, `false` or `unknown`.
2. **A capability says when it is safe to repeat.** `Capability.idempotent` is `true`, `false` or `unknown`; `true` means that performing it again with the same inputs changes nothing more.
3. **A destructive capability states `requires_approval`.** The rule `destructive-capability-states-approval` reports one that does not, as a warning.
4. **The read-only hint is `mutates_state: false`, and the open-world hint has no field.**
5. **Nothing else changes for the MCP server, Agent Skills and UTCP.** A tool is a `Capability`, the server of one connection is a `Connection` of kind `mcp_server`, a tool call is an `Event` of type `mcp_call`, and Agent Skills are documents outside the model.

# Alternatives considered

| Alternative | Pros | Cons | Reason rejected |
|---|---|---|---|
| Add `destructive` alone | One field | An agent cannot tell from the bundle whether a retry is safe | Both hints are set on every tool |
| Change nothing and name the tool under `external_mappings` | No new field | A capability written from a tool list loses both hints | The hints are what a client asks a person about |

# Consequences

- Positive: an agent can tell from the bundle which actions are hard to reverse and which are safe to retry; a tool list becomes capabilities without losing the two hints.
- Negative / accepted debt: the open-world hint is not carried; lint does not check that a destructive capability has `mutates_state: true`.
- Follow-up actions: state both fields on the capabilities of the compute example bundle.

# Related

* [What do Unified.to's MCP server, Agent Skills and UTCP change for COCCE?](/base/questions/unified-mcp-agent-skills-utcp.md)
* [Unified.to MCP server, Agent Skills and UTCP](/base/references/unified-agent-surfaces.md)
* [COCCE Domain Profile](/base/profile.md)
* [DEC-0002](/base/decisions/DEC-0002-follow-unified-api-drift.md)

[^answers]: The owner answers six questions on the open items of the port, MCP hints.
[^question]: What do Unified.to's MCP server, Agent Skills and UTCP change for COCCE?, Why it matters.
[^surfaces]: Unified.to MCP server, Agent Skills and UTCP, Summary and Key points.
[^dec-0002]: DEC-0002, decisions 4 to 8.
