---
type: Reference
title: Unified.to MCP server, Agent Skills and UTCP
description: The three ways Unified.to offers its API to agents outside its OpenAPI document, and the COCCE concept each part maps to.
resource: https://docs.unified.to/mcp/overview
tags: [reference, cocce, unified, mcp]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:09:34Z }
sources:
  - { id: mcp, resource: https://docs.unified.to/mcp/overview, title: "Unified MCP Server, read 2026-11-29", last_modified: 2026-10-12T00:26:00Z }
  - { id: options, resource: https://docs.unified.to/mcp/server-options, title: "MCP Server Options, read 2026-11-29", last_modified: 2026-09-24T19:32:39Z }
  - { id: core, resource: https://docs.unified.to/mcp/core, title: "Core Unified API mode, Tool annotations and Agent Skills, read 2026-11-29" }
  - { id: utcp, resource: https://docs.unified.to/utcp, title: "UTCP, read 2026-11-29" }
  - { id: skills, resource: https://docs.unified.to/skills/install, title: "Install Agent Skills, read 2026-11-29" }
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
  - { id: question, resource: /base/questions/unified-mcp-agent-skills-utcp.md, title: "What do Unified.to's MCP server, Agent Skills and UTCP change for COCCE?" }
---

# Summary

Unified.to runs a remote MCP server on top of its API[^mcp]. With a connection it serves that connection's tools: the ones the integration supports and the connection's permissions allow. Without a connection, a workspace key gets the Core tools, which manage connections, integrations, webhooks and API-call logs. A tool is named by verb, category and object, such as `list_crm_contacts`[^utcp]. URL parameters narrow the tool list: `permissions` takes Unified.to permissions and can only narrow, and `tools` takes tool names with wildcards[^options]. Each tool call counts as one API request[^mcp].

Every tool sets the four MCP tool annotations, `readOnlyHint`, `destructiveHint`, `idempotentHint` and `openWorldHint`, to `true` or `false`[^core]. MCP clients use them to decide when to ask a person before a call. On a connection, a `list` or `get` tool is read-only, and every other tool, `create` included, is destructive and open-world. A connection's server also offers MCP Events, a draft extension: each object the integration sends webhooks for becomes an event type such as `crm_contact.created`, which a client polls or subscribes to[^mcp].

UTCP is a second protocol for the same tools, permissions and billing[^utcp]. Unified.to publishes a manual at `/utcp`, and a client calls each tool over plain HTTP. A tool's tags give its category, object and operation, and say whether it is read-only or destructive. Agent Skills are `SKILL.md` guides that teach a coding agent to build against the API; an agent installs them from the documentation site, and the MCP server serves them in Core mode[^skills][^core]. They are documents. The `genai_skill` object of the API is a different thing: a skill held at an AI provider, which a prompt makes available to the model[^openapi].

# Key points for this project

- An MCP or UTCP tool is a `Capability`: `list_crm_contacts` is the capability `crm_contact_list`, and its Unified.to permission, `crm_contact_read`, goes in `external_mappings.unified`.
- `external_mappings` accepts keys the profile does not declare, so a capability can name its tool under a key such as `mcp`.
- The server of one connection is a `Connection` of `connection_kind: mcp_server`, and its `permissions` list is what the `permissions` parameter narrows.
- A tool call is an `Event` of type `mcp_call`, and an MCP Event is one of type `webhook`. Neither needs a new field.
- `readOnlyHint` is `mutates_state: false`. `destructiveHint` and `idempotentHint` had no field; [DEC-0004](/base/decisions/DEC-0004-destructive-and-idempotent-capabilities.md) adds `destructive` and `idempotent`. `openWorldHint` has no field.
- Agent Skills are documentation and add nothing to the model. A skill an agent installs or uses is an object of type `genai_skill` ([DEC-0003](/base/decisions/DEC-0003-genai-names-agents-skills-memories.md)).
- UTCP adds no information the MCP server lacks, so it needs nothing of its own.

[^mcp]: Unified MCP Server, the introduction and Events.
[^options]: MCP Server Options.
[^core]: Core Unified API mode, Tool annotations and Agent Skills.
[^utcp]: UTCP, the introduction and `GET /utcp`.
[^skills]: Install Agent Skills.
[^openapi]: Unified.to OpenAPI document, the `genai_skill` object and the prompt fields that list skill ids.
