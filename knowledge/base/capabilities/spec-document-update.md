---
type: Capability
id: spec_document_update
title: Update a specification document
description: Edit a Markdown document under spec/ in the checked-out repository.
category: spec
object: document
object_type: spec_document
action: update
capability: spec_document_update
access: write
mutates_state: true
requires_approval: false
destructive: false
idempotent: true
incurs_cost: false
supported_by: [local.shell]
allowed_connections: [local-shell]
policies: [/base/policies/spec-changes.md]
tags: [cocce, capability]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:09:34Z }
sources:
  - { id: answers, resource: /fragments/2026-11-29-open-items-answers.md, title: "Fragment: the owner answers six questions on the open items of the port" }
---

An agent edits a document under `spec/` in the working tree without asking first[^answers]. The owner reviews the edit with the pull request that publishes it ([Create a pull request](/base/capabilities/repo-pull-request-create.md)). The [local shell connection](/base/connections/local-shell.md) performs it under the [Specification change policy](/base/policies/spec-changes.md).

[^answers]: The owner answers six questions on the open items of the port, Approvals.
