---
type: Domain Profile
title: Domain Profile of the compute example
description: A copy of the COCCE Domain Profile, which this bundle keeps because a bundle reads its Domain Profile from its own files.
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
  - { name: cocce-references, types: [Category, ObjectType, Object, Capability, Integration, Connection, Event], command: "python3 ../../../tools/validate-okf-cocce.py --strict" }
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
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:14:40Z }
sources:
  - { id: cocce, resource: https://github.com/evolv3-ai/okf-cocce/blob/main/knowledge/base/profile.md, title: "COCCE Domain Profile" }
  - { id: standard, resource: https://github.com/jisequilla/j3r3-okf-builder/blob/main/standard/OKF-STANDARD.md, title: "OKF standard §4.1: Domain Profile" }
---

# What this bundle holds

The compute of a fictional team at one fictional provider, Example Cloud, described in COCCE's vocabulary. `base/` is organised by type.

This profile is a copy of the COCCE Domain Profile[^cocce]. A bundle that adopts COCCE keeps such a copy at `base/profile.md`: lint reads a shared profile only from the bundle itself or from its own repository at a commit, never from a URL[^standard]. The copy differs from the original in one value, the path from the bundle root to the validator. The tests of this repository fail when the two differ in anything else.

# Types

The seven COCCE types, `Category`, `ObjectType`, `Object`, `Capability`, `Integration`, `Connection` and `Event`, with the fields the original declares[^cocce]. This bundle adds none.

# Families

Each COCCE directory under `base/` holds only its own type, as in the original.

# Validator

The validator `cocce-references` is `tools/validate-okf-cocce.py` of this repository. The command reaches it from this bundle's root, three directories up.

# Questions

The mapped questions are those of the original. A capability of this bundle answers each of them in its frontmatter.

[^cocce]: COCCE Domain Profile, `knowledge/base/profile.md` of this repository, where each type, field and rule is justified.
[^standard]: OKF standard §4.1, Keys, `extends`.
