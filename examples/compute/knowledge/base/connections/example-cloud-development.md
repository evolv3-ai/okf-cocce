---
type: Connection
id: example-cloud-development
title: Example Cloud development connection
description: The team's development account at Example Cloud, where an agent may try things out.
connection_id: example-cloud-development
integration_type: example.cloud
categories: [compute]
permissions: [compute_instance_list, compute_instance_create, compute_instance_start, compute_instance_stop, compute_snapshot_create, compute_usage_read]
environment: development
principal: operations-agent
connection_kind: external_api
auth_model: token_ref
secret_refs:
  token: compute/example-cloud/development
secrets_manager: example.vault
operational_status: available
health: unknown
requires_approval_for: [compute_instance_create]
policies: [/base/policies/compute-changes.md]
tags: [cocce, connection]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:14:14Z }
---

This connection grants six capabilities and leaves out terminating an instance, deploying a service and setting an environment variable. It asks for approval only before [Create an instance](/base/capabilities/compute-instance-create.md), the one capability it grants that requires it. Its token is the key `compute/example-cloud/development` in [Example Vault](/base/integrations/example-vault.md).
