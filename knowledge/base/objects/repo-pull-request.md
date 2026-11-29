---
type: ObjectType
id: repo_pull_request
title: Pull request
description: A proposed merge of one branch of a repository into another.
category: repo
object: pull_request
object_type: repo_pull_request
capabilities: [repo_pull_request_create]
integrations: [github]
external_mappings: { unified: repo_pullrequest }
tags: [cocce, object-type]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:09:34Z }
sources:
  - { id: github, resource: https://github.com/evolv3-ai/okf-cocce/blob/a90a135bcf93589457a3c6c3f3b3ab1fad47c694/okf/integrations/github.md, title: "okf/integrations/github.md" }
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
---

A change to this repository is published through a pull request, which the [GitHub integration](/base/integrations/github.md) serves[^github]. Unified.to names the object `repo_pullrequest`, in one word[^openapi].

[^github]: `okf/integrations/github.md`.
[^openapi]: Unified.to OpenAPI document, the `repo_pullrequest_read` and `repo_pullrequest_write` permissions.
