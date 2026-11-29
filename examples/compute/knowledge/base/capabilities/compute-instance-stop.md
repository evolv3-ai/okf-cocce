---
type: Capability
id: compute_instance_stop
title: Stop an instance
description: Stop a running instance and keep its disk.
category: compute
object: instance
object_type: compute_instance
action: stop
capability: compute_instance_stop
access: execute
mutates_state: true
requires_approval: false
destructive: false
idempotent: true
incurs_cost: false
valid_in_states: [running]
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

A stopped instance can be started again. The production connection still asks for approval, since stopping takes the service down ([Example Cloud production connection](/base/connections/example-cloud-production.md)). Its Unified.to permission is `compute_instance_write`[^openapi].

[^openapi]: Unified.to OpenAPI document, the `Connection.permissions` enum.
