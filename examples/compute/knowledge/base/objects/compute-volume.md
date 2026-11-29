---
type: ObjectType
id: compute_volume
title: Volume
description: Storage that is attached to instances.
category: compute
object: volume
object_type: compute_volume
integrations: [example.cloud]
states: [creating, available, in_use, deleting, error, other]
external_mappings: { unified: compute_volume }
tags: [cocce, object-type]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:14:14Z }
sources:
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
---

A volume outlives the instance it is attached to, and it costs money while it exists. Its states are the values of the object's `status` in Unified.to's data model, in lower case[^openapi].

[^openapi]: Unified.to OpenAPI document, the `ComputeVolume` schema.
