> Decisions: what was decided, why, and what else was considered.

# Decisions

* [DEC-0001: COCCE is a Domain Profile on the knowledge/3.0 standard](DEC-0001-cocce-as-a-domain-profile.md) - COCCE is declared as a Domain Profile in knowledge/base/profile.md and checked by okf-lint; it takes its types and fields from the 1.0 draft, renames the three keys that collide with the standard, keeps events as Knowledge Fragments and writes each identifier's file name in kebab-case. _(draft)_
* [DEC-0002: COCCE follows Unified.to's November 2026 API with compute as its reference category, object states, secret-holding objects, cost and mappings](DEC-0002-follow-unified-api-drift.md) - The COCCE model stays as it is and does not mirror Unified.to's catalogue; compute becomes the reference category for infrastructure, and the profile gains fields for object states, objects that hold secrets, the secrets manager of a connection, cost and the Unified.to identifier a concept maps to. _(draft)_

# Subdirectories

* [architecture](architecture/index.md) - A decision about how a system is built (ADR).
