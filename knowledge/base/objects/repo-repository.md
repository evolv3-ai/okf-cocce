---
type: ObjectType
id: repo_repository
title: Repository
description: A source-control repository, such as the one that holds the OKF-COCCE specification.
category: repo
object: repository
object_type: repo_repository
integrations: [github]
external_mappings: { unified: repo_repository }
tags: [cocce, object-type]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:09:34Z }
sources:
  - { id: github, resource: https://github.com/evolv3-ai/okf-cocce/blob/a90a135bcf93589457a3c6c3f3b3ab1fad47c694/okf/integrations/github.md, title: "okf/integrations/github.md" }
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
---

The [GitHub integration](/base/integrations/github.md) serves repositories[^github]. The object type has the name of Unified.to's `repo_repository`[^openapi]. This bundle describes no capability on it.

[^github]: `okf/integrations/github.md`.
[^openapi]: Unified.to OpenAPI document, the `repo_repository_read` and `repo_repository_write` permissions.
