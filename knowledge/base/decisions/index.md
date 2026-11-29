> Decisions: what was decided, why, and what else was considered.

# Decisions

* [DEC-0001: COCCE is a Domain Profile on the knowledge/3.0 standard](DEC-0001-cocce-as-a-domain-profile.md) - COCCE is declared as a Domain Profile in knowledge/base/profile.md and checked by okf-lint; it takes its types and fields from the 1.0 draft, renames the three keys that collide with the standard, keeps events as Knowledge Fragments and writes each identifier's file name in kebab-case. _(draft)_
* [DEC-0002: COCCE follows Unified.to's November 2026 API with compute as its reference category, object states, secret-holding objects, cost and mappings](DEC-0002-follow-unified-api-drift.md) - The COCCE model stays as it is and does not mirror Unified.to's catalogue; compute becomes the reference category for infrastructure, and the profile gains fields for object states, objects that hold secrets, the secrets manager of a connection, cost and the Unified.to identifier a concept maps to. _(draft)_
* [DEC-0003: Agents, skills and memories are object types of genai](DEC-0003-genai-names-agents-skills-memories.md) - genai is COCCE's reference category for agents, skills and memories, named genai_agent, genai_skill and genai_memory as in Unified.to; the 1.0 draft's agent and skill categories are not used. _(draft)_
* [DEC-0004: A capability says when it is destructive and when it is idempotent](DEC-0004-destructive-and-idempotent-capabilities.md) - The profile gains Capability.destructive and Capability.idempotent, matching two of the four MCP tool hints Unified.to sets on every tool, and a rule that a destructive capability states whether it needs approval; nothing else in COCCE changes for Unified.to's MCP server, Agent Skills and UTCP. _(draft)_

# Subdirectories

* [architecture](architecture/index.md) - A decision about how a system is built (ADR).
