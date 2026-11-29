---
type: ObjectType
id: compute_usage
title: Usage
description: Metered consumption and what it cost.
category: compute
object: usage
object_type: compute_usage
capabilities: [compute_usage_read]
integrations: [example.cloud]
external_mappings: { unified: compute_usage }
tags: [cocce, object-type]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:14:14Z }
sources:
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
---

Usage is read and never changed. It answers what an action that spends money did cost. Unified.to's data model gives it no status, so it lists no states[^openapi].

[^openapi]: Unified.to OpenAPI document, the `ComputeUsage` schema.
