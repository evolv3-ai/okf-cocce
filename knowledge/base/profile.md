---
type: Domain Profile
title: COCCE Domain Profile
description: The COCCE vocabulary as a Domain Profile on top of the built-in one; seven local types (Category, ObjectType, Object, Capability, Integration, Connection, Event), their fields and allowed values, one family per directory, three safety rules, the validator of what lint cannot check and the questions an agent answers before it acts.
tags: [profile, taxonomy, cocce]
status: draft
extends: []
types:
  Category:
    directory: /base/categories/
    description: A domain or control-plane namespace for work, such as repo, infra or mcp
    fields:
      id: { type: string, level: warn, note: "Stable local identifier; equals category" }
      category: { type: string, required: true, note: "The category identifier, lower snake case" }
      objects: { type: list, of: string, level: warn, note: The object type identifiers that belong to the category }
      default_actions: { type: list, of: string, level: warn, note: The actions normally meaningful in the category }
      default_event_types: { type: list, of: string, level: warn, note: The event types normally logged in the category }
      policies: { type: list, of: path, level: warn, note: The policies that apply to the whole category }
      external_mappings: { type: map, keys: { unified: { type: string, note: "The Unified.to identifier it corresponds to" } }, level: warn, note: "The identifier of the same thing in another taxonomy; a bundle may name other keys" }
  ObjectType:
    directory: /base/objects/
    description: A class of thing an agent reads, changes, creates, invokes or observes
    fields:
      id: { type: string, level: warn, note: "Stable local identifier; equals object_type" }
      category: { type: string, required: true, note: The category the object type belongs to }
      object: { type: string, required: true, note: "The object name without its category, lower snake case" }
      object_type: { type: string, required: true, note: "<category>_<object>" }
      capabilities: { type: list, of: string, level: warn, note: The capability identifiers that target the object type }
      integrations: { type: list, of: string, level: warn, note: The integration identifiers that serve the object type }
      schema_ref: { type: string, level: warn, note: "The canonical schema of the object type, as a URI or a path" }
      policies: { type: list, of: path, level: warn, note: The policies that apply to the object type }
      states: { type: list, of: string, level: warn, note: "The states an object of this type can be in, lower snake case" }
      holds_secrets: { type: boolean, level: warn, note: Whether objects of this type carry secret material }
      external_mappings: { type: map, keys: { unified: { type: string, note: "The Unified.to identifier it corresponds to" } }, level: warn, note: "The identifier of the same thing in another taxonomy; a bundle may name other keys" }
  Object:
    directory: /base/objects/
    description: One specific thing of an object type
    fields:
      id: { type: string, level: warn, note: Stable local identifier }
      category: { type: string, required: true, note: The category the object belongs to }
      object: { type: string, required: true, note: The object name without its category }
      object_type: { type: string, required: true, note: The object type it is an instance of }
      object_id: { type: string, required: true, note: "The identifier of the thing in its own system" }
      connections: { type: list, of: string, level: warn, note: The connection identifiers that reach the object }
      capabilities: { type: list, of: string, level: warn, note: The capability identifiers that apply to the object }
      owner: { type: string, level: warn, note: "Who answers for the object: a team or a person" }
      is_secret: { type: boolean, level: warn, note: "Whether the object is itself a secret; the concept then holds a reference, never the value" }
      operational_status: { type: enum, values: [proposed, active, available, restricted, deprecated, blocked, unknown], level: warn, note: "Whether the object can be used now; the draft's status" }
  Capability:
    directory: /base/capabilities/
    description: An action that can be performed against an object type or an object; it describes what is possible and grants nothing
    fields:
      id: { type: string, level: warn, note: "Stable local identifier; equals capability" }
      category: { type: string, required: true, note: The category of the object it acts on }
      object: { type: string, required: true, note: The object name without its category }
      object_type: { type: string, required: true, note: The object type it acts on }
      action: { type: string, required: true, note: "The verb, from the standard action vocabulary where one fits" }
      capability: { type: string, required: true, note: "<category>_<object>_<action>" }
      access: { type: enum, values: [read, write, execute, admin, secret, approval, unknown], level: warn, note: "The access class; unknown is treated as restricted" }
      mutates_state: { type: enum, values: [true, false, unknown], level: warn, note: Whether performing it changes durable state }
      requires_approval: { type: boolean, level: warn, note: Whether a person or a policy must approve it first }
      supported_by: { type: list, of: string, level: warn, note: The integration identifiers that support it }
      allowed_connections: { type: list, of: string, level: warn, note: The connection identifiers that may perform it }
      required_events: { type: list, of: string, level: warn, note: The event types to log when it is attempted }
      input_contract: { type: string, level: warn, note: "The schema of its inputs, as a URI or a path" }
      output_contract: { type: string, level: warn, note: "The schema of its outputs, as a URI or a path" }
      policies: { type: list, of: path, level: warn, note: The policies that govern it }
      valid_in_states: { type: list, of: string, level: warn, note: "The states of the object in which the action may be performed; absent means any" }
      incurs_cost: { type: enum, values: [true, false, unknown], level: warn, note: Whether performing it spends money }
      destructive: { type: enum, values: [true, false, unknown], level: warn, note: Whether its effect is hard to reverse }
      idempotent: { type: enum, values: [true, false, unknown], level: warn, note: Whether performing it again with the same inputs changes nothing more }
      external_mappings: { type: map, keys: { unified: { type: string, note: "The Unified.to identifier it corresponds to" } }, level: warn, note: "The identifier of the same thing in another taxonomy; a bundle may name other keys" }
  Integration:
    directory: /base/integrations/
    description: A provider, tool or runtime that can serve capabilities, apart from any credential
    fields:
      id: { type: string, level: warn, note: Stable local identifier }
      integration_type: { type: string, required: true, note: "The integration identifier, such as github or local.shell" }
      categories: { type: list, of: string, required: true, note: The categories it serves }
      objects: { type: list, of: string, level: warn, note: The object type identifiers it serves }
      capabilities: { type: list, of: string, level: warn, note: The capability identifiers it supports }
      docs: { type: path, level: warn, note: The concept that documents the integration }
      external_mappings: { type: map, keys: { unified: { type: string, note: "The Unified.to identifier it corresponds to" } }, level: warn, note: "The identifier of the same thing in another taxonomy; a bundle may name other keys" }
      operational_status: { type: enum, values: [proposed, active, available, restricted, deprecated, blocked, unknown], level: warn, note: "Whether the integration can be used now; the draft's status" }
  Connection:
    directory: /base/connections/
    description: One bounded, authenticated way to use an integration; it holds references to secrets and never their values
    fields:
      id: { type: string, level: warn, note: "Stable local identifier; equals connection_id" }
      connection_id: { type: string, required: true, note: "The connection identifier, the file name without .md" }
      integration_type: { type: string, required: true, note: The integration it connects to }
      categories: { type: list, of: string, required: true, note: The categories it may act in }
      permissions: { type: list, of: string, required: true, note: The capability identifiers it grants }
      environment: { type: string, level: warn, note: "The environment it reaches: usually local, development, preview or production" }
      principal: { type: string, level: warn, note: The role or actor scope it acts as }
      connection_kind: { type: enum, values: [external_api, local_cli, mcp_server, service_account, human_approval, local_runtime, filesystem, container, ci_runner, unknown], level: warn, note: What kind of binding it is }
      auth_model: { type: string, level: warn, note: "How it authenticates, such as token_ref or workspace_authorization" }
      secret_refs: { type: map, keys: { token: { type: string, note: A reference to the token } }, level: warn, note: "References to secrets by name, never their values; a connection may name other keys" }
      secrets_manager: { type: string, level: warn, note: "The integration that keeps the connection's secrets; each value of secret_refs is a key in it" }
      operational_status: { type: enum, values: [proposed, active, available, restricted, deprecated, blocked, unknown], level: warn, note: "Whether the connection can be used now; the draft's status" }
      health: { type: enum, values: [healthy, degraded, unhealthy, unknown, paused, revoked], level: warn, note: The result of its last health check }
      last_healthy_at: { type: datetime, level: warn, note: When it was last seen healthy }
      last_unhealthy_at: { type: datetime, level: warn, note: When it was last seen unhealthy }
      last_unhealthy_code: { type: string, level: warn, note: Why it was last unhealthy }
      requires_approval_for: { type: list, of: string, level: warn, note: The capability identifiers that need approval on this connection }
      policies: { type: list, of: path, level: warn, note: The policies that govern it }
  Event:
    extends: Knowledge Fragment
    description: The record of one action that was attempted, denied, completed or observed
    fields:
      event_type: { type: enum, values: [api_call, webhook, mcp_call, agent_action, manual_action, state_change, policy_decision, approval_request, approval_result, job_run, build_run, test_run, deployment, rollback, diagnostic, incident, security_event, sync, generation, observation], required: true, level: warn, note: What kind of occurrence it records }
      event_id: { type: string, required: true, note: "Stable identifier that starts with a compact UTC timestamp, such as 20260615T000000Z-<slug>" }
      category: { type: string, required: true, note: The category the action was in }
      object_type: { type: string, required: true, note: The object type the action touched }
      event_status: { type: enum, values: [started, success, failure, partial, skipped, denied, cancelled, unknown], required: true, level: warn, note: "How the action ended; the draft's status" }
      object: { type: string, level: warn, note: The object name without its category }
      object_id: { type: string, level: warn, note: The identifier of the thing the action touched }
      capability: { type: string, level: warn, note: The capability that was exercised }
      action: { type: string, level: warn, note: The verb of that capability }
      connection_id: { type: string, level: warn, note: The connection that performed the action }
      integration_type: { type: string, level: warn, note: The integration behind that connection }
      subject: { type: string, level: warn, note: What the action was about }
      reason: { type: string, level: warn, note: "Why it ended as it did, such as approval_required" }
      correlation_id: { type: string, level: warn, note: The session or run the event belongs to }
      trace_id: { type: string, level: warn, note: The trace the event belongs to }
      idempotency_key: { type: string, level: warn, note: The key that makes a retry of the action safe }
      inputs_redacted: { type: boolean, level: warn, note: Whether the inputs were redacted or summarized }
      outputs_redacted: { type: boolean, level: warn, note: Whether the outputs were redacted or summarized }
      related: { type: list, of: path, level: warn, note: The concepts the event is evidence for }
families:
  /base/categories/:
    types: [Category]
  /base/objects/:
    types: [ObjectType, Object]
  /base/capabilities/:
    types: [Capability]
  /base/integrations/:
    types: [Integration]
  /base/connections/:
    types: [Connection]
forbidden: {}
fixed: {}
by_type: {}
rules:
  - { name: mutating-capability-states-access-and-approval, when: { type: Capability, mutates_state: true }, require: [access, requires_approval], level: warn }
  - { name: costly-capability-states-approval, when: { type: Capability, incurs_cost: true }, require: [requires_approval], level: warn }
  - { name: destructive-capability-states-approval, when: { type: Capability, destructive: true }, require: [requires_approval], level: warn }
validator:
  - { name: cocce-references, types: [Category, ObjectType, Object, Capability, Integration, Connection, Event], command: "python3 ../tools/validate-okf-cocce.py --strict" }
questions:
  - { question: "What category is this task in?", field: Capability.category }
  - { question: "What object type is being touched?", field: Capability.object_type }
  - { question: "What kind of access does the action need?", field: Capability.access }
  - { question: "Must someone approve the action first?", field: Capability.requires_approval }
  - { question: "Does the action spend money?", field: Capability.incurs_cost }
  - { question: "Is the action hard to reverse?", field: Capability.destructive }
  - { question: "Which capabilities does each connection grant?", field: Connection.permissions }
  - { question: "What evidence must be logged for the action?", field: Capability.required_events }
aliases: {}
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:17:35Z }
sources:
  - { id: dec-0001, resource: /base/decisions/DEC-0001-cocce-as-a-domain-profile.md, title: "DEC-0001: COCCE is a Domain Profile on the knowledge/3.0 standard" }
  - { id: dec-0002, resource: /base/decisions/DEC-0002-follow-unified-api-drift.md, title: "DEC-0002: COCCE follows Unified.to's November 2026 API" }
  - { id: dec-0004, resource: /base/decisions/DEC-0004-destructive-and-idempotent-capabilities.md, title: "DEC-0004: A capability says when it is destructive and when it is idempotent" }
  - { id: cocce-spec, resource: https://github.com/evolv3-ai/okf-cocce/blob/a90a135bcf93589457a3c6c3f3b3ab1fad47c694/spec/cocce.md, title: "COCCE v0.1" }
  - { id: domain-profile, resource: https://github.com/jisequilla/j3r3-okf-builder/blob/main/standard/OKF-STANDARD.md, title: "OKF standard §4.1: Domain Profile" }
---

# What this bundle holds

The knowledge of the OKF-COCCE specification repository, described in COCCE's own vocabulary: the categories it works in, its object types, the capabilities an agent may exercise here, the integrations and connections that can perform them, and the policies and playbook that govern the work. `base/` is organised by type. The profile extends no shared profile: the built-in Domain Profile is its only other layer[^domain-profile].

The types and fields are those of the COCCE 1.0 draft, with the changes of [DEC-0001](/base/decisions/DEC-0001-cocce-as-a-domain-profile.md) so they pass this standard's lint[^dec-0001], the fields [DEC-0002](/base/decisions/DEC-0002-follow-unified-api-drift.md) adds after Unified.to's November 2026 API[^dec-0002], and the two [DEC-0004](/base/decisions/DEC-0004-destructive-and-idempotent-capabilities.md) adds for the hints of an MCP tool[^dec-0004].

# Types

Every COCCE type but `Event` stands alone, extending no built-in type. `Policy`, `Playbook` and `Reference` are the built-in types, used as they are.

## Category

A category is the namespace every other COCCE identifier starts with[^cocce-spec].

- `category`: the identifier itself, required; `id` repeats it.
- `objects`, `default_actions`, `default_event_types`: what normally belongs to the category, as identifiers.
- `policies`: the policies that apply to everything in it, as bundle paths.

## ObjectType

- `category`, `object`, `object_type`: required; `object_type` is `<category>_<object>`.
- `capabilities`, `integrations`: the identifiers of what acts on it and what serves it.
- `schema_ref`: where its canonical schema lives. The concept describes the type and never replaces that schema.
- `states`: the states an object of the type can be in. An object's present state is read through the connection and is not stored.
- `holds_secrets`: whether objects of the type carry secret material.

## Object

- `category`, `object`, `object_type`, `object_id`: required; `object_id` is the thing's identifier in its own system.
- `operational_status`: whether it can be used now.
- `is_secret`: whether the object is itself a secret. The concept then holds a reference and never the value.

## Capability

A capability describes a possible action and is never proof that an agent may perform it[^cocce-spec].

- `category`, `object`, `object_type`, `action`, `capability`: required; `capability` is `<category>_<object>_<action>`.
- `access`: `read`, `write`, `execute`, `admin`, `secret`, `approval` or `unknown`.
- `mutates_state`: `true`, `false` or `unknown`.
- `requires_approval`, `allowed_connections`, `required_events`: what must hold before and after the action.
- `valid_in_states`: the states of the object in which the action may be performed.
- `incurs_cost`: `true`, `false` or `unknown`.
- `destructive`: `true`, `false` or `unknown`; whether its effect is hard to reverse.
- `idempotent`: `true`, `false` or `unknown`; whether performing it again with the same inputs changes nothing more.
- Rule `mutating-capability-states-access-and-approval`: a capability that mutates state names its access class and says whether it needs approval.
- Rule `costly-capability-states-approval`: a capability that spends money says whether it needs approval.
- Rule `destructive-capability-states-approval`: a capability whose effect is hard to reverse says whether it needs approval.

## Integration

- `integration_type`, `categories`: required.
- `objects`, `capabilities`: what the provider can serve, apart from any credential.

## Connection

- `connection_id`, `integration_type`, `categories`, `permissions`: required; `permissions` lists the capabilities the connection grants.
- `connection_kind`, `auth_model`, `environment`, `principal`: how and as whom it acts.
- `operational_status`, `health`: whether an agent may select it now.
- `secret_refs`: references to secrets by name, never their values. The profile declares the key `token`; a connection may name others.
- `secrets_manager`: the integration that keeps those secrets.
- `last_unhealthy_code`: why the connection was last unhealthy.

## Event

An `Event` is a `Knowledge Fragment`, so it lives in `fragments/`, is named `YYYY-MM-DD-slug.md`, is immutable after capture and keeps every fragment check.

- `occurred_at`, `participants`, `origin`: the fragment's own fields hold the draft's `timestamp`, `actor` and the place the action ran.
- `event_type`, `event_id`, `category`, `object_type`, `event_status`: required.
- `capability`, `connection_id`, `related`: what the event is evidence for.

## Mappings

`external_mappings` on a Category, ObjectType, Capability or Integration names the same thing in another taxonomy. The profile declares the key `unified`, the Unified.to identifier; a bundle may name others.

# Families

Each COCCE directory holds only its own type, so an agent that opens `base/capabilities/` reads capabilities and nothing else. `/base/objects/` holds both `ObjectType` and `Object`.

# Validator

Lint checks each concept on its own. The validator `cocce-references` checks the concepts against each other, and lint runs it only with `--run-validators`[^domain-profile]. It is [`tools/validate-okf-cocce.py`](https://github.com/evolv3-ai/okf-cocce/blob/main/tools/validate-okf-cocce.py), and the command reaches it from the bundle root.

- Each identifier in `objects`, `capabilities`, `permissions`, `allowed_connections`, `supported_by` and the other reference fields names a concept of the bundle.
- `object_type` is `<category>_<object>`, `capability` is `<object_type>_<action>`, and `id` repeats the identifier.
- The file of a category, object type, capability or connection is its identifier in kebab-case.
- No two concepts define one identifier.
- A capability's `valid_in_states` are among the `states` of its object type.

An identifier that names no concept is a warning, and the command passes `--strict`, so in this bundle it fails the run[^dec-0001].

# Questions

Before acting, an agent answers five questions: what category the task is in, what object it touches, what capability is requested, which connection can perform it and what event to log[^cocce-spec]. The mapped questions are answered from the frontmatter of `Capability` and `Connection`; a concept without the field is the gap.

[^dec-0001]: DEC-0001, decisions 2 to 5 and Consequences.
[^dec-0002]: DEC-0002, decisions 4 and 6 to 10.
[^dec-0004]: DEC-0004, decisions 1 to 3.
[^cocce-spec]: COCCE v0.1, `spec/cocce.md`.
[^domain-profile]: OKF standard §4.1.
