---
type: Category
id: compute
title: Compute
description: Cloud compute, sandboxes and app hosting, covering instances, storage, hosted services and what they cost.
category: compute
objects: [compute_instance, compute_template, compute_gputype, compute_region, compute_volume, compute_snapshot, compute_usage, compute_key, compute_service, compute_deployment, compute_domain, compute_envvar]
default_actions: [list, read, create, update, delete, start, stop, restart, pause, resume, terminate, deploy, rollback]
default_event_types: [api_call, state_change, deployment, rollback, approval_request, approval_result]
policies: [/base/policies/compute-changes.md]
external_mappings: { unified: compute }
tags: [cocce, category]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:14:14Z }
sources:
  - { id: docs, resource: https://docs.unified.to/compute/overview, title: "Compute & Hosting API overview, read 2026-11-29" }
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
---

`compute` is COCCE's reference category for infrastructure. Its twelve object types are those of Unified.to's Compute & Hosting API, which manages compute across providers through one interface[^docs]. Unified.to names the category `compute`[^openapi].

[^docs]: Compute & Hosting API overview.
[^openapi]: Unified.to OpenAPI document, the `Connection.categories` enum.
