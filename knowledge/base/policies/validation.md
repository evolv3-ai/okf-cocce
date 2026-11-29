---
type: Policy
title: Validation policy
description: A repository change passes OKF-COCCE validation before it is published.
tags: [cocce, policy]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T21:05:00Z }
sources:
  - { id: original, resource: https://github.com/evolv3-ai/okf-cocce/blob/main/okf/policies/validation.md, title: "okf/policies/validation.md" }
  - { id: event-template, resource: https://github.com/evolv3-ai/okf-cocce/blob/main/okf/events/validation.md, title: "okf/events/validation.md" }
---

# Scope

Every change to this repository before it is published[^original].

# Rule

- SHOULD: run the validator before finalizing a change.
- SHOULD: record the validator command, its result and the links to the change as an event when the run is material to a release or a pull request[^event-template].

# Verification / controls

- GitHub Actions runs the validator on every pull request.

# Related

* [Run repository validation](/base/capabilities/spec-validator-run.md)

[^original]: `okf/policies/validation.md`.
[^event-template]: `okf/events/validation.md`, the validation event template.
