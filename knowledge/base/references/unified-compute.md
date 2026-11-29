---
type: Reference
title: Unified.to Compute & Hosting data model
description: The twelve objects of Unified.to's compute API and the COCCE object type each one maps to.
resource: https://docs.unified.to/compute/overview
tags: [reference, cocce, compute, unified]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:20:00Z }
sources:
  - { id: original, resource: https://docs.unified.to/compute/overview, title: "Compute & Hosting API overview, read 2026-11-29" }
  - { id: openapi, resource: https://api.unified.to/openapi.json, title: "Unified.to API, OpenAPI 3.0 document, read 2026-11-29" }
  - { id: fragment, resource: /fragments/2026-11-29-unified-api-drift.md, title: "Fragment: Unified.to API drift since the June 2026 analysis" }
---

# Summary

Unified.to's Compute & Hosting API manages cloud compute, AI sandboxes and app hosting across providers through one interface[^original]. It names sixteen providers, among them RunPod, AWS EC2, DigitalOcean, Linode, Hetzner Cloud, E2B, Daytona, Render and Vercel. Its data model has twelve objects, each with a read permission and, for nine of them, a write permission[^openapi]. Every request goes to the provider, and write-only values such as environment variables and secrets are never returned.

# Key points for this project

- `compute` is COCCE's reference category for infrastructure ([DEC-0002](/base/decisions/DEC-0002-follow-unified-api-drift.md)). The object types below replace the 1.0 draft's `infra_server` and `infra_deployment` examples.

| COCCE object type | What it is | Notes |
|---|---|---|
| `compute_instance` | A container, virtual machine, bare-metal machine or sandbox | Has states; `start`, `stop`, `restart`, `pause`, `resume` and `terminate` are each valid only in some |
| `compute_template` | The image and start command an instance is built from | |
| `compute_gputype` | A GPU machine type, with its prices and availability | Read-only |
| `compute_region` | A provider region | Read-only |
| `compute_volume` | Storage attached to instances | Has states |
| `compute_snapshot` | A memory or disk snapshot of an instance or a volume | Has states |
| `compute_usage` | Metered consumption and its cost | Read-only |
| `compute_key` | An SSH key, a registry credential or a secret | `holds_secrets: true` |
| `compute_service` | A hosted web service, worker, cron job or static site | Has states |
| `compute_deployment` | One build and release of a service | Recorded as an Event of type `deployment` or `rollback` |
| `compute_domain` | A domain name bound to a service | |
| `compute_envvar` | An environment variable of a service | `holds_secrets: true`; one that is secret is `is_secret: true` |

- Unified.to's permissions end in `read` or `write` only. A COCCE capability names the action (`compute_instance_stop`) and carries the permission it corresponds to in `external_mappings.unified` (`compute_instance_write`).
- Creating an instance, a volume or a service spends money: such a capability is `incurs_cost: true`.

[^original]: Compute & Hosting API overview.
[^openapi]: Unified.to OpenAPI document, the `/compute` paths and the `Connection.permissions` enum.
