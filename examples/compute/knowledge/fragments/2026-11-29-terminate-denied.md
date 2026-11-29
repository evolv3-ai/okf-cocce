---
type: Event
title: Terminating web-1 in production was denied for lack of approval
description: The operations agent asked to terminate a production instance and was stopped because nobody had approved it.
tags: [cocce, event]
status: draft
occurred_at: 2026-11-29T09:30:00Z
origin: The operations agent's session on the production account
participants: [process:operations-agent]
distillation_status: distilled
event_type: policy_decision
event_id: 20261129T093000Z-terminate-web-1-denied
category: compute
object_type: compute_instance
event_status: denied
object: instance
object_id: web-1
capability: compute_instance_terminate
action: terminate
connection_id: example-cloud-production
integration_type: example.cloud
reason: approval_required
inputs_redacted: false
outputs_redacted: false
related: [/base/capabilities/compute-instance-terminate.md, /base/connections/example-cloud-production.md, /base/policies/compute-changes.md]
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:14:14Z }
---

# Record

The agent read the instance `web-1` through the production connection and found it `stopped`, a state in which terminating is valid. The capability requires approval and the connection lists it in `requires_approval_for`. No approval was on record, so the agent did not call the provider and asked the team lead instead.

# Distillation

| Item | Kind | Outcome | Concept |
|---|---|---|---|
| Terminating web-1 denied for lack of approval | fact | Kept as the record of the event | no concept (the event is evidence and adds no knowledge) |
