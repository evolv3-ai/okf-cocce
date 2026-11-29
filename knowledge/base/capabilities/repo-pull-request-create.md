---
type: Capability
id: repo_pull_request_create
title: Create a pull request
description: Open a pull request that proposes a change to this repository.
category: repo
object: pull_request
object_type: repo_pull_request
action: create
capability: repo_pull_request_create
access: write
mutates_state: true
requires_approval: true
destructive: false
idempotent: false
incurs_cost: false
supported_by: [github]
allowed_connections: [github-repository]
required_events: [approval_result]
policies: [/base/policies/validation.md]
external_mappings: { unified: repo_pullrequest_write }
tags: [cocce, capability]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:09:34Z }
sources:
  - { id: answers, resource: /fragments/2026-11-29-open-items-answers.md, title: "Fragment: the owner answers six questions on the open items of the port" }
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
---

An agent asks the owner before it opens a pull request on this repository[^answers]. The [GitHub repository connection](/base/connections/github-repository.md) performs it, and the change passes the [Validation policy](/base/policies/validation.md) first. Its Unified.to permission is `repo_pullrequest_write`[^openapi].

[^answers]: The owner answers six questions on the open items of the port, Approvals.
[^openapi]: Unified.to OpenAPI document, the `Connection.permissions` enum.
