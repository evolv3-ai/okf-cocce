---
type: Connection
id: github-repository
title: GitHub repository connection
description: Human or automation-mediated GitHub access for pull requests.
connection_id: github-repository
integration_type: github
categories: [repo]
permissions: [repo_pull_request_create]
requires_approval_for: [repo_pull_request_create]
auth_model: external
secret_refs:
  token: configured-outside-okf
operational_status: available
tags: [cocce, connection]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:09:34Z }
sources:
  - { id: answers, resource: /fragments/2026-11-29-open-items-answers.md, title: "Fragment: the owner answers six questions on the open items of the port" }
  - { id: original, resource: https://github.com/evolv3-ai/okf-cocce/blob/a90a135bcf93589457a3c6c3f3b3ab1fad47c694/okf/connections/github.md, title: "okf/connections/github.md" }
---

This connection stores no token, password, private key or credential value[^original]. The [GitHub integration](/base/integrations/github.md) is what it connects to. It grants [Create a pull request](/base/capabilities/repo-pull-request-create.md), which needs the owner's approval[^answers].

[^original]: `okf/connections/github.md`.
[^answers]: The owner answers six questions on the open items of the port, Approvals.
