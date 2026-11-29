---
type: ObjectType
id: compute_template
title: Template
description: The image and start command an instance is built from.
category: compute
object: template
object_type: compute_template
integrations: [example.cloud]
states: [pending, building, ready, failed, other]
external_mappings: { unified: compute_template }
tags: [cocce, object-type]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:14:14Z }
sources:
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
---

An instance is created from a template. A template is usable once it is `ready`. Its states are the values of the object's `status` in Unified.to's data model, in lower case[^openapi].

[^openapi]: Unified.to OpenAPI document, the `ComputeTemplate` schema.
