---
type: ObjectType
id: compute_envvar
title: Environment variable
description: An environment variable of a service.
category: compute
object: envvar
object_type: compute_envvar
capabilities: [compute_envvar_update]
integrations: [example.cloud]
holds_secrets: true
external_mappings: { unified: compute_envvar }
tags: [cocce, object-type]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:14:14Z }
sources:
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
---

An environment variable can hold a secret. The provider stores the value and never returns it, so a capability that sets one is of access class `secret`. Unified.to's data model gives it no status, so it lists no states[^openapi].

[^openapi]: Unified.to OpenAPI document, the `ComputeEnvvar` schema.
