---
type: ObjectType
id: compute_gputype
title: GPU type
description: A GPU machine type, with its prices and availability.
category: compute
object: gputype
object_type: compute_gputype
integrations: [example.cloud]
external_mappings: { unified: compute_gputype }
tags: [cocce, object-type]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:14:14Z }
sources:
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
---

A GPU type is read and never changed: the provider defines it. Its prices say what creating an instance of that type costs. Unified.to's data model gives it no status, so it lists no states[^openapi].

[^openapi]: Unified.to OpenAPI document, the `ComputeGputype` schema.
