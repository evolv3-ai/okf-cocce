---
type: ObjectType
id: compute_deployment
title: Deployment
description: One build and release of a service.
category: compute
object: deployment
object_type: compute_deployment
integrations: [example.cloud]
states: [queued, building, deploying, live, failed, canceled, superseded, other]
external_mappings: { unified: compute_deployment }
tags: [cocce, object-type]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:14:14Z }
sources:
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
---

A deployment is a record of something that happened: who triggered it, from which commit, and how it ended. An agent logs each one as an `Event` of type `deployment` or `rollback`. Its states are the values of the object's `status` in Unified.to's data model, in lower case[^openapi].

[^openapi]: Unified.to OpenAPI document, the `ComputeDeployment` schema.
