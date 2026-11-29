---
type: ObjectType
id: compute_snapshot
title: Snapshot
description: A memory or disk snapshot of an instance or a volume.
category: compute
object: snapshot
object_type: compute_snapshot
capabilities: [compute_snapshot_create]
integrations: [example.cloud]
states: [creating, ready, failed, deleting, other]
external_mappings: { unified: compute_snapshot }
tags: [cocce, object-type]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:14:14Z }
sources:
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
---

A snapshot is the way back from a change to an instance or a volume. It costs money while it is kept. Its states are the values of the object's `status` in Unified.to's data model, in lower case[^openapi].

[^openapi]: Unified.to OpenAPI document, the `ComputeSnapshot` schema.
