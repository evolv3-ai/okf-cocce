---
type: Open Question
title: What do Unified.to's MCP server, Agent Skills and UTCP change for COCCE?
description: Whether the three agent-facing offerings in Unified.to's documentation call for a change to COCCE.
tags: [question, cocce, unified, mcp]
status: draft
owner: human:evolv3ai
question_status: open
asked_in: /fragments/2026-11-29-unified-api-drift.md
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:20:00Z }
sources:
  - { id: fragment, resource: /fragments/2026-11-29-unified-api-drift.md, title: "Fragment: Unified.to API drift since the June 2026 analysis" }
---

# Question

Do Unified.to's MCP server, Agent Skills and UTCP add anything COCCE should model, beyond what its OpenAPI document shows?

# Why it matters

COCCE maps an MCP tool to a capability and an MCP call to an event. If Unified.to now exposes its API to agents through these three, the mapping in [DEC-0002](/base/decisions/DEC-0002-follow-unified-api-drift.md) covers only the part its OpenAPI document describes.

# What is known

- Unified.to's documentation menu lists an MCP server, Agent Skills and UTCP[^fragment].
- None of the three has a path in the OpenAPI document, and none was read[^fragment].
- `ApiCall.type` includes `mcp`, as it did in June[^fragment].

[^fragment]: Unified.to API drift since the June 2026 analysis, Outside the OpenAPI document and Core objects.
