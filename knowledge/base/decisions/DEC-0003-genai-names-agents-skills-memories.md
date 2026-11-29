---
type: Decision
title: "DEC-0003: Agents, skills and memories are object types of genai"
description: genai is COCCE's reference category for agents, skills and memories, named genai_agent, genai_skill and genai_memory as in Unified.to; the 1.0 draft's agent and skill categories are not used.
tags: [decision, cocce, unified, genai]
status: draft
decision_id: DEC-0003
decision_status: accepted
supersedes:
superseded_by:
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:09:34Z }
sources:
  - { id: answers, resource: /fragments/2026-11-29-open-items-answers.md, title: "Fragment: the owner answers six questions on the open items of the port" }
  - { id: question, resource: /base/questions/agent-and-skill-category-names.md, title: "Should the agent and skill categories follow Unified.to's genai objects?" }
  - { id: fragment, resource: /fragments/2026-11-29-unified-api-drift.md, title: "Fragment: Unified.to API drift since the June 2026 analysis" }
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
  - { id: dec-0002, resource: /base/decisions/DEC-0002-follow-unified-api-drift.md, title: "DEC-0002: COCCE follows Unified.to's November 2026 API" }
---

# Context

The 1.0 draft lists `agent` and `skill` among its categories and gives `agent_skill_install` as a capability[^question]. Unified.to names the same things as objects of one category, `genai`[^fragment]. Its API has paths and read and write permissions for `genai_agent`, `genai_skill` and `genai_memory`[^openapi]. [DEC-0002](/base/decisions/DEC-0002-follow-unified-api-drift.md) took `compute` as the reference category for infrastructure so that a bundle shares its names with Unified.to, and left this choice open[^dec-0002]. The owner chose to follow `genai`[^answers].

**Worked example.**

- Before: a bundle describes installing a skill as `agent_skill_install`, in the category `agent`. Its Unified.to counterpart is under `genai_skill`, so the same action has two unrelated names.
- After: the capability is `genai_skill_install`, on the object type `genai_skill` in the category `genai`, with `external_mappings.unified: genai_skill_write`.

# Decision

1. **`genai` is the reference category for agents, skills and memories.**
2. **An agent is `genai_agent`, a skill is `genai_skill` and a memory is `genai_memory`.**
3. **`agent` and `skill` are not COCCE categories.** The draft's `agent_skill_install` is `genai_skill_install`.
4. **A capability on one of the three names its Unified.to permission** in `external_mappings.unified`, such as `genai_agent_read` or `genai_memory_write`.
5. **The profile does not change.** A bundle declares the categories it works in, as DEC-0002 decides.

# Alternatives considered

| Alternative | Pros | Cons | Reason rejected |
|---|---|---|---|
| Keep the draft's `agent` and `skill` categories and map them through `external_mappings.unified` | The draft's names stay | Two vocabularies for the same objects, and a category named `skill` has no object name of its own | One vocabulary, as for compute |

# Consequences

- Positive: a bundle that describes agents, skills and memories uses the names of Unified.to's API, and each capability maps to one of its permissions.
- Negative / accepted debt: a bundle written with the draft's `agent` or `skill` categories is renamed.
- Follow-up actions: none in this bundle, which describes no agent, skill or memory.

# Related

* [Should the agent and skill categories follow Unified.to's genai objects?](/base/questions/agent-and-skill-category-names.md)
* [DEC-0002](/base/decisions/DEC-0002-follow-unified-api-drift.md)
* [COCCE Domain Profile](/base/profile.md)

[^answers]: The owner answers six questions on the open items of the port, genai names.
[^question]: Should the agent and skill categories follow Unified.to's genai objects?, What is known.
[^fragment]: Unified.to API drift since the June 2026 analysis, genai.
[^openapi]: Unified.to OpenAPI document, the `/genai` paths and the `Connection.permissions` enum.
[^dec-0002]: DEC-0002, decision 3 and Related.
