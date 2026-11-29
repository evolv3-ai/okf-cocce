---
type: Integration
id: local-shell
title: Local shell
description: Local command execution for validation and repository maintenance.
integration_type: local.shell
categories: [repo, spec]
objects: [spec_validator, spec_document]
capabilities: [spec_validator_run, spec_document_update]
tags: [cocce, integration]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:09:34Z }
sources:
  - { id: original, resource: https://github.com/evolv3-ai/okf-cocce/blob/a90a135bcf93589457a3c6c3f3b3ab1fad47c694/okf/integrations/local-shell.md, title: "okf/integrations/local-shell.md" }
---

The local shell runs validator and test commands and edits files inside the repository workspace[^original].

[^original]: `okf/integrations/local-shell.md`.
