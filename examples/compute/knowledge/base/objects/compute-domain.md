---
type: ObjectType
id: compute_domain
title: Domain
description: A domain name bound to a service.
category: compute
object: domain
object_type: compute_domain
integrations: [example.cloud]
states: [pending, verified, failed, other]
external_mappings: { unified: compute_domain }
tags: [cocce, object-type]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:14:14Z }
sources:
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
---

A domain serves traffic once it is `verified`. Its states are the values of the object's `status` in Unified.to's data model, in lower case[^openapi].

[^openapi]: Unified.to OpenAPI document, the `ComputeDomain` schema.
