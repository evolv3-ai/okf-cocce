---
type: Capability
id: compute_instance_start
title: Start an instance
description: Start a stopped instance.
category: compute
object: instance
object_type: compute_instance
action: start
capability: compute_instance_start
access: execute
mutates_state: true
requires_approval: false
destructive: false
idempotent: true
incurs_cost: true
valid_in_states: [stopped]
supported_by: [example.cloud]
allowed_connections: [example-cloud-production, example-cloud-development]
required_events: [api_call, state_change]
policies: [/base/policies/compute-changes.md]
external_mappings: { unified: compute_instance_write }
tags: [cocce, capability]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:14:14Z }
sources:
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
---

A running instance bills by the hour, and the instance was approved when it was created, so starting it again needs no approval of its own. Its Unified.to permission is `compute_instance_write`[^openapi].

[^openapi]: Unified.to OpenAPI document, the `Connection.permissions` enum.
