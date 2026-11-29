---
type: Capability
id: compute_instance_terminate
title: Terminate an instance
description: Delete an instance and its local disk for good.
category: compute
object: instance
object_type: compute_instance
action: terminate
capability: compute_instance_terminate
access: admin
mutates_state: true
requires_approval: true
destructive: true
idempotent: true
incurs_cost: false
valid_in_states: [running, stopped, paused, error]
supported_by: [example.cloud]
allowed_connections: [example-cloud-production]
required_events: [approval_result, api_call, state_change]
policies: [/base/policies/compute-changes.md]
external_mappings: { unified: compute_instance_write }
tags: [cocce, capability]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:14:14Z }
sources:
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
---

A terminated instance cannot be brought back, so a person approves it first under the [Compute change policy](/base/policies/compute-changes.md). A [snapshot](/base/capabilities/compute-snapshot-create.md) taken before is the only way back. Its Unified.to permission is `compute_instance_write`[^openapi].

[^openapi]: Unified.to OpenAPI document, the `Connection.permissions` enum.
