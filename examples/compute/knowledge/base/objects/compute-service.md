---
type: ObjectType
id: compute_service
title: Service
description: A hosted web service, worker, cron job or static site.
category: compute
object: service
object_type: compute_service
capabilities: [compute_service_deploy]
integrations: [example.cloud]
states: [creating, deploying, live, suspended, failed, other]
external_mappings: { unified: compute_service }
tags: [cocce, object-type]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:14:14Z }
sources:
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
---

A service is what the team's users reach. Each release of it is a deployment. Its states are the values of the object's `status` in Unified.to's data model, in lower case[^openapi].

[^openapi]: Unified.to OpenAPI document, the `ComputeService` schema.
