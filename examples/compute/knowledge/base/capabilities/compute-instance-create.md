---
type: Capability
id: compute_instance_create
title: Create an instance
description: Create an instance from a template in a region.
category: compute
object: instance
object_type: compute_instance
action: create
capability: compute_instance_create
access: write
mutates_state: true
requires_approval: true
destructive: false
idempotent: false
incurs_cost: true
supported_by: [example.cloud]
allowed_connections: [example-cloud-production, example-cloud-development]
required_events: [approval_result, api_call, state_change]
policies: [/base/policies/compute-changes.md]
external_mappings: { unified: compute_instance_write }
tags: [cocce, capability]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:14:14Z }
sources:
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
---

A new instance bills from the moment it is created, so a person approves it first under the [Compute change policy](/base/policies/compute-changes.md). Creating twice makes two instances. Its Unified.to permission is `compute_instance_write`[^openapi].

[^openapi]: Unified.to OpenAPI document, the `Connection.permissions` enum.
