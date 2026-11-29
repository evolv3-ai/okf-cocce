---
type: Integration
id: example-vault
title: Example Vault
description: A fictional secrets manager that keeps the tokens of the connections.
integration_type: example.vault
categories: [secrets]
operational_status: available
tags: [cocce, integration]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:14:14Z }
---

Example Vault keeps each connection's token. A connection names it in `secrets_manager`, and each value of its `secret_refs` is a key in it.
