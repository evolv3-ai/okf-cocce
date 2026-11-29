# COCCE

COCCE describes work an agent may do as five linked notions: a **category** of work, an **object** in it, a **capability** on that object, a **connection** that can perform the capability, and an **event** that records what happened.

A bundle that describes them grants nothing. Permission still comes from the tools, hosts, approval systems and people around the agent. The bundle tells the agent what to check and whom to ask.

Every type, field, allowed value and rule below is declared in the [COCCE Domain Profile](../knowledge/base/profile.md), which is the checked form.

## The seven types

| Type | Lives in | Identified by | What it is |
|---|---|---|---|
| `Category` | `base/categories/` | `category` | A domain of work, such as `repo` or `compute` |
| `ObjectType` | `base/objects/` | `object_type` | A class of thing an agent reads or changes |
| `Object` | `base/objects/` | `object_id` | One specific thing of an object type |
| `Capability` | `base/capabilities/` | `capability` | An action on an object type |
| `Integration` | `base/integrations/` | `integration_type` | A provider, tool or runtime, apart from any credential |
| `Connection` | `base/connections/` | `connection_id` | One bounded, authenticated way to use an integration |
| `Event` | `fragments/` | `event_id` | The record of one action attempted, denied, completed or observed |

Policies, playbooks and references are the standard's own types, used as they are.

## Identifiers

- A category is lower snake case: `compute`.
- An object type is `<category>_<object>`: `compute_instance`.
- A capability is `<category>_<object>_<action>`: `compute_instance_stop`. The action comes from the [action vocabulary](actions.md) where one fits.
- A file is named after its identifier, with each underscore written as a hyphen: `compute-instance-stop.md`.
- Concepts refer to each other by identifier (`capabilities`, `permissions`, `allowed_connections`), and to policies and documents by bundle path.

The validator checks the grammar and that each identifier names a concept. See [Conformance](conformance.md).

## What a capability states

A capability says what an agent must know before it performs the action.

| Field | It answers |
|---|---|
| `access` | What kind of access the action needs: `read`, `write`, `execute`, `admin`, `secret`, `approval` or `unknown` |
| `mutates_state` | Whether it changes durable state |
| `requires_approval` | Whether a person or a policy must approve it first |
| `destructive` | Whether its effect is hard to reverse |
| `idempotent` | Whether performing it again with the same inputs changes nothing more |
| `incurs_cost` | Whether it spends money |
| `valid_in_states` | The states of the object in which it may be performed |
| `allowed_connections` | Which connections may perform it |
| `required_events` | What evidence to log |

Three rules hold. A capability that mutates state names its `access` and states `requires_approval`. A capability that spends money states `requires_approval`. A destructive capability states `requires_approval`. An `access` of `unknown` is treated as restricted.

## States

An object type lists the `states` an object of it can be in. A capability lists the states it is valid in. The present state of an object is never stored in the bundle: the agent reads it through the connection when it acts.

## Connections and secrets

A connection lists the capabilities it grants in `permissions`, and those that need approval on it in `requires_approval_for`. The same capability can need approval in production and none in development.

A bundle never holds a secret value. A connection names its secrets in `secret_refs` and the integration that keeps them in `secrets_manager`. An object type whose objects carry secret material is marked `holds_secrets`, and a capability that handles the value is of access class `secret`.

## Events

An event is a Knowledge Fragment of type `Event`. It lives in `fragments/`, is named `YYYY-MM-DD-slug.md` and is not changed after capture. It names the capability, the connection and how the action ended (`event_status`), and it holds no secret and no raw payload.

## Reference categories

A bundle declares the categories it works in. Two categories have shared names, taken from Unified.to's API, so that bundles agree:

- `compute`, for infrastructure: twelve object types from `compute_instance` to `compute_envvar`. The [compute example](../examples/compute/knowledge/index.md) uses all twelve.
- `genai`, for agents, skills and memories: `genai_agent`, `genai_skill` and `genai_memory`.

A concept names its counterpart in another taxonomy in `external_mappings`, such as `unified: compute_instance_write`.

## Tools

An MCP or UTCP tool is a capability. The server of one connection is a connection of kind `mcp_server`, and a tool call is an event of type `mcp_call`. The read-only, destructive and idempotent hints of an MCP tool are `mutates_state`, `destructive` and `idempotent`.
