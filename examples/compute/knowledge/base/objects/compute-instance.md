---
type: ObjectType
id: compute_instance
title: Instance
description: A container, virtual machine, bare-metal machine or sandbox.
category: compute
object: instance
object_type: compute_instance
capabilities: [compute_instance_list, compute_instance_create, compute_instance_start, compute_instance_stop, compute_instance_terminate]
integrations: [example.cloud]
states: [provisioning, starting, running, stopping, stopped, pausing, paused, resuming, restarting, terminating, terminated, preempted, error, other]
external_mappings: { unified: compute_instance }
tags: [cocce, object-type]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:14:14Z }
sources:
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
---

An instance is the unit an agent starts, stops and terminates. Each of those actions is valid only in some states, which the capability lists in `valid_in_states`. Its states are the values of the object's `status` in Unified.to's data model, in lower case[^openapi].

[^openapi]: Unified.to OpenAPI document, the `ComputeInstance` schema.
