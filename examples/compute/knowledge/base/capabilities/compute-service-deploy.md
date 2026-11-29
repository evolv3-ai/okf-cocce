---
type: Capability
id: compute_service_deploy
title: Deploy a service
description: Build and release a new version of a hosted service.
category: compute
object: service
object_type: compute_service
action: deploy
capability: compute_service_deploy
access: execute
mutates_state: true
requires_approval: true
destructive: false
idempotent: false
incurs_cost: unknown
valid_in_states: [live, suspended, failed]
supported_by: [example.cloud]
allowed_connections: [example-cloud-production]
required_events: [approval_result, deployment]
policies: [/base/policies/compute-changes.md]
external_mappings: { unified: compute_deployment_write }
tags: [cocce, capability]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:14:14Z }
sources:
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
---

A deploy replaces the version the team's users reach, and an earlier deployment can be released again, so it is not destructive. Whether a build spends money depends on the plan, which this bundle does not record. In Unified.to a deploy is a write to `compute_deployment`. Its Unified.to permission is `compute_deployment_write`[^openapi].

[^openapi]: Unified.to OpenAPI document, the `Connection.permissions` enum.
