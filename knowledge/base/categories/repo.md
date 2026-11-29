---
type: Category
id: repo
title: Repository
description: Source control and repository hosting for OKF-COCCE, covering the repository and its pull requests.
category: repo
objects: [repo_repository, repo_pull_request]
external_mappings: { unified: repo }
tags: [cocce, category]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:09:34Z }
sources:
  - { id: github, resource: https://github.com/evolv3-ai/okf-cocce/blob/a90a135bcf93589457a3c6c3f3b3ab1fad47c694/okf/integrations/github.md, title: "okf/integrations/github.md" }
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
---

This category covers the repository that holds the specification and the pull requests that change it[^github]. Unified.to names the same category `repo`[^openapi].

[^github]: `okf/integrations/github.md`, which names `repo_repository` and `repo_pull_request`.
[^openapi]: Unified.to OpenAPI document, the `Connection.categories` enum.
