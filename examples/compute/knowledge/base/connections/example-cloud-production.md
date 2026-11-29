---
type: Connection
id: example-cloud-production
title: Example Cloud production connection
description: The team's production account at Example Cloud, used by the operations agent.
connection_id: example-cloud-production
integration_type: example.cloud
categories: [compute]
permissions: [compute_instance_list, compute_instance_create, compute_instance_start, compute_instance_stop, compute_instance_terminate, compute_snapshot_create, compute_usage_read, compute_service_deploy, compute_envvar_update]
environment: production
principal: operations-agent
connection_kind: external_api
auth_model: token_ref
secret_refs:
  token: compute/example-cloud/production
secrets_manager: example.vault
operational_status: available
health: unknown
requires_approval_for: [compute_instance_create, compute_instance_stop, compute_instance_terminate, compute_service_deploy, compute_envvar_update]
policies: [/base/policies/compute-changes.md]
tags: [cocce, connection]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:14:14Z }
---

This connection grants every capability of the bundle. It asks for approval before each capability that requires it and before [Stop an instance](/base/capabilities/compute-instance-stop.md), which needs none elsewhere: in production a stopped instance is an outage. Its token is the key `compute/example-cloud/production` in [Example Vault](/base/integrations/example-vault.md), and the concept holds no secret value.
