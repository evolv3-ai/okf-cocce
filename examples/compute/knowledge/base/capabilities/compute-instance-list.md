---
type: Capability
id: compute_instance_list
title: List instances
description: List the instances the connection can see, each with its present state.
category: compute
object: instance
object_type: compute_instance
action: list
capability: compute_instance_list
access: read
mutates_state: false
requires_approval: false
destructive: false
idempotent: true
incurs_cost: false
supported_by: [example.cloud]
allowed_connections: [example-cloud-production, example-cloud-development]
external_mappings: { unified: compute_instance_read }
tags: [cocce, capability]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:14:14Z }
sources:
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
---

An agent lists the instances to read the present state of one before it acts on it. The state is read through the connection each time and is never stored in the bundle. Its Unified.to permission is `compute_instance_read`[^openapi].

[^openapi]: Unified.to OpenAPI document, the `Connection.permissions` enum.
