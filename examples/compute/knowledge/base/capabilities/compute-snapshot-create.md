---
type: Capability
id: compute_snapshot_create
title: Create a snapshot
description: Take a disk snapshot of an instance or a volume.
category: compute
object: snapshot
object_type: compute_snapshot
action: create
capability: compute_snapshot_create
access: write
mutates_state: true
requires_approval: false
destructive: false
idempotent: false
incurs_cost: true
supported_by: [example.cloud]
allowed_connections: [example-cloud-production, example-cloud-development]
required_events: [api_call]
policies: [/base/policies/compute-changes.md]
external_mappings: { unified: compute_snapshot_write }
tags: [cocce, capability]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:14:14Z }
sources:
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
---

A snapshot costs little and protects against a mistake, so an agent takes one without asking. It changes nothing on the instance or the volume it is taken of. Its Unified.to permission is `compute_snapshot_write`[^openapi].

[^openapi]: Unified.to OpenAPI document, the `Connection.permissions` enum.
