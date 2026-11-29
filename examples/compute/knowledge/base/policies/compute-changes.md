---
type: Policy
title: Compute change policy
description: A person approves an action on the team's compute before an agent performs it when the action spends money by itself or cannot be undone.
tags: [cocce, policy, compute]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:14:14Z }
---

# Scope

Every capability of the `compute` category that an agent performs through a connection of this bundle. Reading is left out.

# Rule

- MUST: get a person's approval before a capability whose `requires_approval` is `true`, and before any capability the connection lists in `requires_approval_for`.
- MUST: read the present state of the object through the connection, and act only when it is one of the capability's `valid_in_states`.
- MUST NOT: write the value of a key or an environment variable into the bundle or into an event.
- SHOULD: take a snapshot before terminating an instance.

# Exceptions and exception process

No standing exception. The team lead grants one for a single action, in writing, and the event that records the action links it.

# Verification / controls

- `okf-lint` reports a capability that mutates state, spends money or is destructive and does not state `requires_approval`, on every run.
- The validator reports a capability whose `valid_in_states` are not states of its object type, on every run with `--run-validators`.

# Related

* [Create an instance](/base/capabilities/compute-instance-create.md)
* [Terminate an instance](/base/capabilities/compute-instance-terminate.md)
* [Example Cloud production connection](/base/connections/example-cloud-production.md)
