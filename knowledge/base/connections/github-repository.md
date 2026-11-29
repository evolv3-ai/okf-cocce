---
type: Connection
id: github-repository
title: GitHub repository connection
description: Human or automation-mediated GitHub access for pull requests and workflows.
connection_id: github-repository
integration_type: github
categories: [repo, ci]
permissions: [repo_pull_request_create]
auth_model: external
secret_refs:
  token: configured-outside-okf
operational_status: available
tags: [cocce, connection]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T21:05:00Z }
sources:
  - { id: original, resource: https://github.com/evolv3-ai/okf-cocce/blob/main/okf/connections/github.md, title: "okf/connections/github.md" }
---

This connection stores no token, password, private key or credential value[^original]. The [GitHub integration](/base/integrations/github.md) is what it connects to.

[^original]: `okf/connections/github.md`.
