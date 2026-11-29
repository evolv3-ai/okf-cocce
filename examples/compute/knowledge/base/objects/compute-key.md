---
type: ObjectType
id: compute_key
title: Key
description: An SSH key, a registry credential or a secret held at the provider.
category: compute
object: key
object_type: compute_key
integrations: [example.cloud]
holds_secrets: true
external_mappings: { unified: compute_key }
tags: [cocce, object-type]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:14:14Z }
sources:
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
---

A key holds secret material. A concept of this bundle names a key by reference and never holds its value, and the provider never returns it. Unified.to's data model gives it no status, so it lists no states[^openapi].

[^openapi]: Unified.to OpenAPI document, the `ComputeKey` schema.
