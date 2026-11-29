---
type: Capability
id: compute_envvar_update
title: Update an environment variable
description: Set the value of an environment variable of a service.
category: compute
object: envvar
object_type: compute_envvar
action: update
capability: compute_envvar_update
access: secret
mutates_state: true
requires_approval: true
destructive: true
idempotent: true
incurs_cost: false
supported_by: [example.cloud]
allowed_connections: [example-cloud-production]
required_events: [approval_result, api_call]
policies: [/base/policies/compute-changes.md]
external_mappings: { unified: compute_envvar_write }
tags: [cocce, capability]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:14:14Z }
sources:
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
---

The old value is overwritten and the provider never returns it, so the change is hard to reverse. The event that records it holds no value: its inputs are redacted. Its Unified.to permission is `compute_envvar_write`[^openapi].

[^openapi]: Unified.to OpenAPI document, the `Connection.permissions` enum.
