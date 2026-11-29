---
type: Connection
id: local-shell
title: Local shell connection
description: Bounded local shell access in the checked-out repository workspace.
connection_id: local-shell
integration_type: local.shell
categories: [repo, spec]
permissions: [spec_validator_run]
auth_model: workspace-process
operational_status: available
tags: [cocce, connection]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T21:05:00Z }
sources:
  - { id: original, resource: https://github.com/evolv3-ai/okf-cocce/blob/main/okf/connections/local-shell.md, title: "okf/connections/local-shell.md" }
---

Use this connection for local validation commands[^original]. It grants [Run repository validation](/base/capabilities/spec-validator-run.md) and holds no secret value.

[^original]: `okf/connections/local-shell.md`.
