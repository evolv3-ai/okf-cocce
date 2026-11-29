# Bundle history

## 2026-11-29
* **Initialization**: `knowledge/` structure created with the knowledge/3.0 profile (OKF v0.2).
* **Creation**: [COCCE Domain Profile](/base/profile.md), declaring the seven COCCE types, their fields and families.
* **Creation**: [DEC-0001](/base/decisions/DEC-0001-cocce-as-a-domain-profile.md), proposed: COCCE is a Domain Profile on the knowledge/3.0 standard.
* **Creation**: the concepts of `okf/` ported into `base/` and `fragments/`, renamed to the 1.0 draft's grammar: one category, one object type, one capability, two integrations, two connections, three policies, one playbook, one reference and one event.
* **Update**: [DEC-0001](/base/decisions/DEC-0001-cocce-as-a-domain-profile.md) accepted by the owner ([fragment](/fragments/2026-11-29-dec-0001-accepted.md)).
* **Creation**: [fragment](/fragments/2026-11-29-unified-api-drift.md) on the drift of Unified.to's API since June 2026, distilled.
* **Creation**: [DEC-0002](/base/decisions/DEC-0002-follow-unified-api-drift.md): COCCE follows Unified.to's November 2026 API.
* **Creation**: [Unified.to Compute & Hosting data model](/base/references/unified-compute.md).
* **Creation**: two open questions, on [the agent and skill category names](/base/questions/agent-and-skill-category-names.md) and on [Unified.to's MCP server, Agent Skills and UTCP](/base/questions/unified-mcp-agent-skills-utcp.md).
* **Update**: [COCCE Domain Profile](/base/profile.md): the fields and the rule of DEC-0002.
* **Update**: [DEC-0002](/base/decisions/DEC-0002-follow-unified-api-drift.md) accepted by the owner ([fragment](/fragments/2026-11-29-dec-0002-accepted.md)).
* **Creation**: [fragment](/fragments/2026-11-29-open-items-answers.md) with the owner's answers to six questions on the open items of the port, distilled.
* **Creation**: [Unified.to MCP server, Agent Skills and UTCP](/base/references/unified-agent-surfaces.md).
* **Creation**: [DEC-0003](/base/decisions/DEC-0003-genai-names-agents-skills-memories.md), accepted: agents, skills and memories are object types of `genai`.
* **Creation**: [DEC-0004](/base/decisions/DEC-0004-destructive-and-idempotent-capabilities.md), accepted: a capability says when it is destructive and when it is idempotent.
* **Update**: the questions on [the agent and skill category names](/base/questions/agent-and-skill-category-names.md) and on [Unified.to's MCP server, Agent Skills and UTCP](/base/questions/unified-mcp-agent-skills-utcp.md) answered by DEC-0003 and DEC-0004.
* **Update**: [COCCE Domain Profile](/base/profile.md): `destructive` and `idempotent` on a Capability, the rule `destructive-capability-states-approval` and its mapped question (DEC-0004).
* **Creation**: the concepts that identifiers named and no file defined: the category [repo](/base/categories/repo.md), the object types [repo_repository](/base/objects/repo-repository.md), [repo_pull_request](/base/objects/repo-pull-request.md), [spec_example_bundle](/base/objects/spec-example-bundle.md) and [spec_validator](/base/objects/spec-validator.md), and the capabilities [repo_pull_request_create](/base/capabilities/repo-pull-request-create.md) and [spec_document_update](/base/capabilities/spec-document-update.md).
* **Update**: the [GitHub](/base/connections/github-repository.md) and [local shell](/base/connections/local-shell.md) connections and the [GitHub](/base/integrations/github.md) and [local shell](/base/integrations/local-shell.md) integrations: the capabilities each grants or serves, approval for creating a pull request, and the category `ci` removed, since the bundle describes no object in it.
* **Update**: [Run repository validation](/base/capabilities/spec-validator-run.md): `destructive`, `idempotent` and `supported_by`.
* **Update**: [COCCE Domain Profile](/base/profile.md): the validator `cocce-references`, which checks identifier references, the naming grammar, file names, duplicates and states.
* **Update**: [Validation policy](/base/policies/validation.md), [Run repository validation](/base/capabilities/spec-validator-run.md), [Specification change policy](/base/policies/spec-changes.md), [Specification document](/base/objects/spec-document.md) and [Source documents](/base/references/source-documents.md): validation is okf-lint with the validator, CI takes lint from okf-builder at a pinned commit, and `spec/` explains the profile.
* **Update**: the sources that pointed at files of `okf/` name them at the commit of v0.1, since `okf/` is removed (DEC-0001, decision 8).
