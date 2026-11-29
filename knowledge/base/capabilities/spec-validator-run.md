---
type: Capability
id: spec_validator_run
title: Run repository validation
description: Run okf-lint with the COCCE validator on the bundle and the example, and the validator's tests.
category: spec
object: validator
object_type: spec_validator
action: run
capability: spec_validator_run
access: execute
mutates_state: false
destructive: false
idempotent: true
supported_by: [local.shell]
allowed_connections: [local-shell]
required_events: [test_run]
tags: [cocce, capability]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:17:35Z }
sources:
  - { id: original, resource: https://github.com/evolv3-ai/okf-cocce/blob/a90a135bcf93589457a3c6c3f3b3ab1fad47c694/okf/capabilities/validation.md, title: "okf/capabilities/validation.md" }
---

Run validation before finalizing a change[^original]. The commands are in [`AGENTS.md`](https://github.com/evolv3-ai/okf-cocce/blob/main/AGENTS.md): `okf-lint --strict --run-validators` on `knowledge/` and on the example bundle, then the unit tests. Lint runs the [validator](/base/objects/spec-validator.md) through the profile. The [local shell connection](/base/connections/local-shell.md) performs it.

[^original]: `okf/capabilities/validation.md`, where the capability is named `repo_validation_run`.
