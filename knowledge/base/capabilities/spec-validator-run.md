---
type: Capability
id: spec_validator_run
title: Run repository validation
description: Validate required files, OKF frontmatter, links, COCCE fields and connection secret hygiene.
category: spec
object: validator
object_type: spec_validator
action: run
capability: spec_validator_run
access: execute
mutates_state: false
allowed_connections: [local-shell]
required_events: [test_run]
tags: [cocce, capability]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T21:05:00Z }
sources:
  - { id: original, resource: https://github.com/evolv3-ai/okf-cocce/blob/main/okf/capabilities/validation.md, title: "okf/capabilities/validation.md" }
---

Run `python3 tools/validate-okf-cocce.py .` before finalizing changes[^original]. The [local shell connection](/base/connections/local-shell.md) performs it.

[^original]: `okf/capabilities/validation.md`, where the capability is named `repo_validation_run`.
