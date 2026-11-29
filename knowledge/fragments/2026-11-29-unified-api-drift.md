---
type: Knowledge Fragment
title: "Unified.to API drift since the June 2026 analysis"
description: A comparison of Unified.to's public OpenAPI document of 2026-11-29 with the June 2026 analysis COCCE was derived from, and the owner's direction on addressing the drift.
tags: [fragment, cocce, unified, drift]
status: draft
occurred_at: 2026-11-29
origin: Working session on the port of COCCE to a Domain Profile
participants: [human:evolv3ai, okf-builder/claude-fable-5-2]
distillation_status: distilled
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T21:40:00Z }
sources:
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
  - { id: compute-docs, resource: https://docs.unified.to/compute/overview, title: "Compute & Hosting API overview, read 2026-11-29" }
---

# Record

## Size of the API

The June figures are those the June 2026 analysis reports for `unified.to-openapi-202606.json`. That file was not found, and no archived copy of the document exists for that month. The November figures are counted from the document read on 2026-11-29 (SHA-256 `99c3351f7e862bfc87afa5c25f26b0a093cbafb5a9be3a320b66f0ae641b8529`).

| | June 2026 | 2026-11-29 |
|---|---|---|
| Paths | 283 | 542 |
| Operations | 703 | 1,233 |
| Component schemas | 1,167 | 2,306 |
| Integration categories | 30 | 44 |
| Permissions | not reported | 481 |

## Categories

The 44 categories of the `Connection.categories` enum: `passthrough`, `hris`, `ats`, `auth`, `saml`, `crm`, `enrich`, `martech`, `ticketing`, `uc`, `accounting`, `storage`, `commerce`, `payment`, `genai`, `messaging`, `kms`, `task`, `scim`, `lms`, `repo`, `metadata`, `calendar`, `verification`, `ads`, `analytics`, `forms`, `shipping`, `assessment`, `signing`, `clubs`, `datastore`, `cdp`, `performance`, `social`, `legal`, `compute`, `healthcare`, `property`, `plm`, `qms`, `dms`, `fhir`, `printing`.

The June analysis names 25 of its 30. Nineteen of today's 44 are not among those 25: `passthrough`, `saml`, `enrich`, `martech`, `ticketing`, `uc`, `analytics`, `cdp`, `performance`, `social`, `legal`, `compute`, `healthcare`, `property`, `plm`, `qms`, `dms`, `fhir`, `printing`. Five of the nineteen were among the 30 in June without being named, so fourteen are new; which five cannot be told from the analysis.

## Permission grammar

The grammar is unchanged: `<category>_<object>_<read|write>`. Of 481 permissions, 256 end in `read`, 224 in `write` and one is `webhook`. Unified.to has no action finer than read and write.

## The compute API

`compute` has 23 paths and 21 permissions over twelve objects: `instance`, `template`, `gputype`, `region`, `volume`, `snapshot`, `usage`, `key`, `service`, `deployment`, `domain`, `envvar`. `gputype`, `region` and `usage` are read-only.

Unified.to describes it as managing "cloud compute, AI sandboxes, and app hosting across multiple providers", and names RunPod, Vast.ai, SF Compute, Crusoe, Nebius, AWS EC2, DigitalOcean, Linode, Scaleway, Hetzner Cloud, E2B, Daytona, Vercel Sandbox, Runloop, Render and Vercel.

What its data model carries that the COCCE 1.0 draft has no field for:

- **State and the actions it allows.** An instance has a `status` of fourteen values (`PROVISIONING` to `TERMINATED`, `PREEMPTED`, `ERROR`) and `allowed_actions`, a list drawn from `START`, `STOP`, `RESTART`, `PAUSE`, `RESUME`, `TERMINATE`: the actions valid for that object in its present state.
- **Objects that are secrets.** A `key` holds `private_key` and `secret`; an `envvar` holds `value` and `is_secret`. The documentation says such values "are sent to the provider and never returned".
- **Cost.** `usage` holds `quantity`, `unit` (`GPU_HOUR`, `VCPU_SECOND`, `GB_MONTH`) and `cost_amount`; a GPU type holds prices per market (`ON_DEMAND`, `SPOT`, `RESERVED`, `COMMUNITY`).
- **Environment as a fixed set.** Deployments and environment variables name `PRODUCTION`, `PREVIEW` or `DEVELOPMENT`.
- **A deployment as a record.** It has `status`, `trigger` (`GIT`, `MANUAL`, `API`, `ROLLBACK`), the commit, `started_at`, `finished_at` and `error`.

## Core objects

- `Connection`: `integration_type`, `permissions` and `categories` are required, as in June. It also carries `is_paused`, `environment`, `last_healthy_at`, `last_unhealthy_at`, `last_unhealthy_code`, `secretsmanager_id` and `secretsmanager_key`.
- `IntegrationSupport`: its values are still `supported-required`, `supported` and `not-supported`.
- `ApiCall`: its `type` is still `login`, `webhook`, `inbound` or `mcp`. It carries `is_billable`.
- `Webhook`: `event` is `created`, `updated` or `deleted`; `webhook_type` is `virtual` or `native`; 258 object types can be subscribed to, the twelve compute objects among them.
- `Notification`: 21 events about the life of connections, integrations, webhooks and the workspace, such as `CONNECTION_UNHEALTHY` and `WEBHOOK_PAUSED`.

## Secrets

`/unified/secretsmanager` registers a customer's own secrets manager, of type `aws`, `azure`, `gcp`, `hashicorp`, `composio`, `1password`, `bitwarden`, `doppler`, `akeyless`, `pipedream` or `alibabacloud`. A connection then names where its credential is kept by `secretsmanager_id` and `secretsmanager_key`. The June analysis describes COCCE's `secret_refs` as a departure from Unified.to's connection, which carried the tokens.

## genai

`genai` has eight objects: `model`, `prompt`, `embedding`, `task`, `agent`, `skill`, `memory`, `organization`. The June analysis names only `genai_prompt`.

## Outside the OpenAPI document

Unified.to's documentation menu lists an MCP server, Agent Skills and UTCP. None has a path in the OpenAPI document, and they were not read.

## The owner's direction

- The Unified.to APIs have drifted, and COCCE likely needs to address the drift.
- The compute API is highly relevant to COCCE and should be included.
- Any other new or missing API should be considered.
- Proposed order: adopt the first profile, then make the drift a change on top of it.

# Distillation

| Item | Kind | Outcome | Concept |
|---|---|---|---|
| Size of the API | fact | Cited in the Context | [DEC-0002](/base/decisions/DEC-0002-follow-unified-api-drift.md) |
| Categories | fact | Decision 2: the catalogue is not mirrored | [DEC-0002](/base/decisions/DEC-0002-follow-unified-api-drift.md) |
| Permission grammar | confirmation | Decision 1: the model does not change | [DEC-0002](/base/decisions/DEC-0002-follow-unified-api-drift.md) |
| The compute API | addition | The reference category and the fields for states, secrets and cost | [Unified.to Compute & Hosting data model](/base/references/unified-compute.md), [DEC-0002](/base/decisions/DEC-0002-follow-unified-api-drift.md), [COCCE Domain Profile](/base/profile.md) |
| Core objects | addition | `last_unhealthy_code` on a connection | [DEC-0002](/base/decisions/DEC-0002-follow-unified-api-drift.md), [COCCE Domain Profile](/base/profile.md) |
| Secrets | addition | `secrets_manager` on a connection | [DEC-0002](/base/decisions/DEC-0002-follow-unified-api-drift.md), [COCCE Domain Profile](/base/profile.md) |
| genai | question | Left open | [Should the agent and skill categories follow Unified.to's genai objects?](/base/questions/agent-and-skill-category-names.md) |
| Outside the OpenAPI document | question | Left open | [What do Unified.to's MCP server, Agent Skills and UTCP change for COCCE?](/base/questions/unified-mcp-agent-skills-utcp.md) |
| The owner's direction | proposal | A proposed decision that builds on the accepted baseline | [DEC-0002](/base/decisions/DEC-0002-follow-unified-api-drift.md) |
