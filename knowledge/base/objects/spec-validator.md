---
type: ObjectType
id: spec_validator
title: Validator
description: The tool that checks what okf-lint cannot check in a bundle that declares the COCCE profile.
category: spec
object: validator
object_type: spec_validator
capabilities: [spec_validator_run]
integrations: [local.shell]
policies: [/base/policies/validation.md]
tags: [cocce, object-type]
status: draft
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:09:34Z }
sources:
  - { id: original, resource: https://github.com/evolv3-ai/okf-cocce/blob/a90a135bcf93589457a3c6c3f3b3ab1fad47c694/okf/categories/specification.md, title: "okf/categories/specification.md" }
  - { id: tool, resource: https://github.com/evolv3-ai/okf-cocce/blob/main/tools/validate-okf-cocce.py, title: "tools/validate-okf-cocce.py" }
---

The validator is [`tools/validate-okf-cocce.py`](https://github.com/evolv3-ai/okf-cocce/blob/main/tools/validate-okf-cocce.py)[^tool]. The [local shell integration](/base/integrations/local-shell.md) runs it[^original].

[^original]: `okf/categories/specification.md`, where the object is named `validation_tool`.
[^tool]: `tools/validate-okf-cocce.py`.
