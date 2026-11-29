---
type: Connection
id: local-shell
title: Local shell connection
description: Bounded local shell access in the checked-out repository workspace.
connection_id: local-shell
integration_type: local.shell
categories: [repo, spec]
permissions: [spec_validator_run, spec_document_update]
auth_model: workspace-process
operational_status: available
tags: [cocce, connection]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:09:34Z }
sources:
  - { id: answers, resource: /fragments/2026-11-29-open-items-answers.md, title: "Fragment: the owner answers six questions on the open items of the port" }
  - { id: original, resource: https://github.com/evolv3-ai/okf-cocce/blob/a90a135bcf93589457a3c6c3f3b3ab1fad47c694/okf/connections/local-shell.md, title: "okf/connections/local-shell.md" }
---

Use this connection for local validation commands[^original]. It grants [Run repository validation](/base/capabilities/spec-validator-run.md) and [Update a specification document](/base/capabilities/spec-document-update.md), neither of which needs approval[^answers]. It holds no secret value.

[^original]: `okf/connections/local-shell.md`.
[^answers]: The owner answers six questions on the open items of the port, Approvals.
