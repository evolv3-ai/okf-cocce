---
type: Reference
title: Unified.to Compute & Hosting data model
description: The data model the twelve compute object types of this bundle are named after.
resource: https://docs.unified.to/compute/overview
tags: [reference, cocce, compute, unified]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:14:14Z }
sources:
  - { id: original, resource: https://docs.unified.to/compute/overview, title: "Compute & Hosting API overview, read 2026-11-29" }
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
---

# Summary

Unified.to's Compute & Hosting API manages cloud compute, sandboxes and app hosting across providers through one interface[^original]. Its data model has twelve objects. Each has a read permission, and nine have a write permission[^openapi]. Seven of the objects carry a status with a fixed set of values.

# Key points for this project

- Each object type of this bundle has the name of a Unified.to object and names it in `external_mappings.unified`.
- The `states` of an object type are the values of that object's status, in lower case.
- Unified.to's permissions end in `read` or `write`. A capability of this bundle names the action, such as `compute_instance_stop`, and carries the permission, `compute_instance_write`, in `external_mappings.unified`.

[^original]: Compute & Hosting API overview.
[^openapi]: Unified.to OpenAPI document, the `/compute` paths and the `Connection.permissions` enum.
