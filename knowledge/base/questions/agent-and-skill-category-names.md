---
type: Open Question
title: Should the agent and skill categories follow Unified.to's genai objects?
description: Whether COCCE's agent and skill categories keep their own names or follow Unified.to's genai_agent, genai_skill and genai_memory.
tags: [question, cocce, unified, genai]
status: draft
owner: human:evolv3ai
question_status: answered
answered_by: /base/decisions/DEC-0003-genai-names-agents-skills-memories.md
asked_in: /fragments/2026-11-29-unified-api-drift.md
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:09:34Z }
sources:
  - { id: fragment, resource: /fragments/2026-11-29-unified-api-drift.md, title: "Fragment: Unified.to API drift since the June 2026 analysis" }
---

# Question

Do COCCE's `agent` and `skill` categories keep their own names, or do agents, skills and memories become object types of `genai`, as in Unified.to?

# Why it matters

A bundle that describes agents and their skills needs one set of identifiers. With two, a capability such as `agent_skill_install` and its Unified.to counterpart under `genai_skill` name the same action differently, and [DEC-0002](/base/decisions/DEC-0002-follow-unified-api-drift.md) leaves the choice open.

# What is known

- The 1.0 draft lists `agent` and `skill` among its categories and gives `agent_skill_install` as a capability.
- Unified.to's `genai` category has eight objects: `model`, `prompt`, `embedding`, `task`, `agent`, `skill`, `memory`, `organization`[^fragment].
- The June 2026 analysis names only `genai_prompt`[^fragment].

# Answer

Agents, skills and memories are the object types `genai_agent`, `genai_skill` and `genai_memory`, and `agent` and `skill` are not COCCE categories: [DEC-0003](/base/decisions/DEC-0003-genai-names-agents-skills-memories.md).

[^fragment]: Unified.to API drift since the June 2026 analysis, genai.
