---
type: Policy
title: Validation policy
description: A repository change passes okf-lint, the COCCE validator and the tests before it is published.
tags: [cocce, policy]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:17:35Z }
sources:
  - { id: answers, resource: /fragments/2026-11-29-open-items-answers.md, title: "Fragment: the owner answers six questions on the open items of the port" }
  - { id: original, resource: https://github.com/evolv3-ai/okf-cocce/blob/a90a135bcf93589457a3c6c3f3b3ab1fad47c694/okf/policies/validation.md, title: "okf/policies/validation.md" }
  - { id: event-template, resource: https://github.com/evolv3-ai/okf-cocce/blob/a90a135bcf93589457a3c6c3f3b3ab1fad47c694/okf/events/validation.md, title: "okf/events/validation.md" }
---

# Scope

Every change to this repository before it is published[^original].

# Rule

- MUST: pass `okf-lint --strict --run-validators` on `knowledge/` and on each example bundle, with no error and no warning, before a change is published.
- MUST: pass the validator's unit tests.
- SHOULD: record the validator command, its result and the links to the change as an event when the run is material to a release or a pull request[^event-template].

# Verification / controls

- GitHub Actions runs the unit tests and `okf-lint --strict --run-validators` on every pull request and on every push to `main`. It takes lint from okf-builder at a pinned commit[^answers].

# Related

* [Run repository validation](/base/capabilities/spec-validator-run.md)

[^original]: `okf/policies/validation.md`.
[^answers]: The owner answers six questions on the open items of the port, CI lint.
[^event-template]: `okf/events/validation.md`, the validation event template.
