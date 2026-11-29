---
type: Policy
title: Secrets policy
description: Connection concepts hold references to secrets and never the secret values.
tags: [cocce, policy, secrets]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T21:05:00Z }
sources:
  - { id: original, resource: https://github.com/evolv3-ai/okf-cocce/blob/a90a135bcf93589457a3c6c3f3b3ab1fad47c694/okf/policies/secrets.md, title: "okf/policies/secrets.md" }
---

# Scope

Every `Connection` concept of this bundle[^original].

# Rule

- MUST NOT: store a token, password, private key or other credential material in a connection concept.
- SHOULD: name a secret by reference: an environment variable name, a vault path, a key identifier or an approval path.

# Verification / controls

- `okf-lint` reports a credential in any bundle file as `SECRET_IN_BUNDLE`, on every run.

# Related

* [GitHub repository connection](/base/connections/github-repository.md)
* [Local shell connection](/base/connections/local-shell.md)

[^original]: `okf/policies/secrets.md`.
