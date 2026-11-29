---
type: ObjectType
id: compute_region
title: Region
description: A provider region an instance or a volume is placed in.
category: compute
object: region
object_type: compute_region
integrations: [example.cloud]
external_mappings: { unified: compute_region }
tags: [cocce, object-type]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:14:14Z }
sources:
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
---

A region is read and never changed: the provider defines it. Unified.to's data model gives it no status, so it lists no states[^openapi].

[^openapi]: Unified.to OpenAPI document, the `ComputeRegion` schema.
