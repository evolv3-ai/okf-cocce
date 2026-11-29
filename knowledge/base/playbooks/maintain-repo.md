---
type: Playbook
title: Maintain the OKF-COCCE repository
description: Agent playbook for safe repository maintenance.
tags: [cocce, playbook]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T21:05:00Z }
sources:
  - { id: original, resource: https://github.com/evolv3-ai/okf-cocce/blob/a90a135bcf93589457a3c6c3f3b3ab1fad47c694/okf/playbooks/maintain-repo.md, title: "okf/playbooks/maintain-repo.md" }
---

# When to apply

Before making any change to this repository[^original].

# Steps

1. Read the [README](https://github.com/evolv3-ai/okf-cocce/blob/main/README.md), the [spec index](https://github.com/evolv3-ai/okf-cocce/blob/main/spec/index.md), the [bundle index](/index.md) and the [COCCE Domain Profile](/base/profile.md).
2. Make concise changes.
3. Update the spec and the examples together for a normative change ([Specification change policy](/base/policies/spec-changes.md)).
4. Run validation ([Run repository validation](/base/capabilities/spec-validator-run.md)).
5. Store no secret in a connection concept ([Secrets policy](/base/policies/secrets.md)).

# Related

* [Validation policy](/base/policies/validation.md)

[^original]: `okf/playbooks/maintain-repo.md`.
