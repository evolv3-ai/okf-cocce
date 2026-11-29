---
type: Knowledge Fragment
title: "The owner answers six questions on the open items of the port"
description: Six structured questions put to the owner on the genai names, the MCP tool hints, approvals in this repository, the text of spec/, two deletions and lint in CI, with the options offered and the owner's answers.
tags: [fragment, cocce, decision]
status: draft
occurred_at: 2026-11-29
origin: Structured questions in a working session on the port of COCCE to a Domain Profile
participants: [human:evolv3ai, okf-builder/claude-fable-5-2]
distillation_status: distilled
generated: { by: okf-builder/claude-fable-5-2, at: 2026-11-29T22:09:34Z }
---

# Record

The agent asked each question as a structured question with fixed options. Each option is given as its label and its description, as shown to the owner. The owner chose one option per question.

## genai names

Question:

> Open question 1 of the COCCE bundle: should agents, skills and memories be object types of the `genai` category, as Unified.to names them (`genai_agent`, `genai_skill`, `genai_memory`), or keep the 1.0 draft's own `agent` and `skill` categories?

Options:

- **Follow genai (Recommended)**: Same reasoning as compute in DEC-0002: one shared vocabulary. The draft's `agent_skill_install` becomes `genai_skill_install`. Unified.to's API has paths and read/write permissions for all three. No bundle on this branch uses the old names; awesome-okf would be renamed with its other DEC-0001 renames.
- **Keep agent and skill**: The draft's categories stay as COCCE's own names. A concept points at its Unified.to counterpart through `external_mappings.unified` (for example `genai_skill_read`).

Answer:

> Follow genai (Recommended)

## MCP hints

Question:

> Open question 2: I read Unified.to's MCP server, Agent Skills and UTCP pages. Tool names, permission narrowing, events and skills all map onto fields COCCE already has. The one gap: every MCP tool carries four hints (read-only, destructive, idempotent, open-world) and a COCCE Capability only has `mutates_state`. Should the profile gain fields for them?

Options:

- **Add destructive + idempotent (Recommended)**: Two optional Capability fields, each true / false / unknown, and a warn-level rule that a destructive capability states `requires_approval`. Recorded as a new decision building on DEC-0002. An agent can then tell from the bundle which actions are hard to reverse and which are safe to retry.
- **Add destructive only**: One optional field and the approval rule. Whether a retry is safe stays unrecorded.
- **No profile change**: The answer records that nothing changes. A capability may name its MCP tool under `external_mappings.mcp`; the hints are not carried.

Answer:

> Add destructive + idempotent (Recommended)

## Approvals

Question:

> The okf-cocce repo's own bundle names two capabilities that have no file: creating a pull request (`repo_pull_request_create`) and editing a file under spec/ (`spec_document_update`). Which need your approval before an agent performs them? (I will also write the four missing object types and the `repo` category, and drop the `ci` category reference, since the bundle describes no CI object.)

Options:

- **PR yes, spec edit no (Recommended)**: `repo_pull_request_create`: requires_approval true, listed in the GitHub connection's `requires_approval_for`. `spec_document_update`: requires_approval false, granted on the local-shell connection, governed by the spec change policy; the edit is reviewed when the pull request is.
- **Both need approval**: An agent asks before editing spec/ as well as before opening a pull request.
- **Neither needs approval**: An agent may edit spec/ and open a pull request without asking.

Answer:

> PR yes, spec edit no (Recommended)

## spec/ text

Question:

> spec/ still publishes v0.1 and the old okf/ layout. How much of the private 1.0 draft should the rewritten spec/ publish? (spec/okf.md becomes a pointer to Google's Apache-2.0 spec with credit either way, and credit to Unified.to returns.)

Options:

- **Short spec + action list (Recommended)**: spec/ is rewritten short in new words and points at the profile as the checked form. The only thing taken as-is from the draft is its list of about sixty action verbs in six groups (section 10.1), plus start, stop and terminate, which gives the action vocabulary its home.
- **Short spec, no draft lists**: As above without the verb list. The action vocabulary stays unpublished and DEC-0002's follow-up for it stays open.
- **Publish the draft in full**: The 2,347-line draft goes into spec/ as the historical 1.0 draft, next to the short spec. This reverses the June removal from the public history.

Answer:

> Short spec + action list (Recommended)

## Deletions

Question:

> Every concept in okf/ is ported to knowledge/, and the five examples/*/index.md are stubs that break the reserved-file rule. Once the rewritten validator and tests no longer read them, may I delete okf/ and the five stub examples, with one real compute example bundle taking the examples' place? (Deleted in the working tree only; nothing is committed or pushed.)

Options:

- **Delete both (Recommended)**: okf/ and the five stub examples are removed after the validator rewrite; examples/ holds the new compute bundle.
- **Delete okf/ only**: The stub examples stay as they are and keep failing the reserved-file rule; the compute bundle is added beside them.
- **Keep both for now**: Nothing is deleted this session. The old validator's checks of okf/ are dropped, but the directory stays.

Answer:

> Delete both (Recommended)

## CI lint

Question:

> okf-lint lives in the okf-builder plugin, not in okf-cocce. How should okf-cocce's GitHub Actions workflow get it?

Options:

- **Check out okf-builder, pinned (Recommended)**: The workflow checks out your public fork evolv3ai/j3r3-okf-builder at a pinned commit and runs its okf_lint.py with --strict and --run-validators. No Apache-2.0 code is copied into this MIT repo; updating means changing one commit id.
- **Vendor the pack**: Copy the output of `just copilot` (scripts, templates, standard) into okf-cocce with its Apache-2.0 license. CI needs no second checkout, and the copy has to be refreshed by hand.
- **No lint in CI**: CI runs only this repo's validator and unit tests. Lint is run locally, as now.

Answer:

> Check out okf-builder, pinned (Recommended)

# Distillation

| Item | Kind | Outcome | Concept |
|---|---|---|---|
| genai names | decision | Agents, skills and memories are object types of `genai`; the question is answered | [DEC-0003](/base/decisions/DEC-0003-genai-names-agents-skills-memories.md), [Should the agent and skill categories follow Unified.to's genai objects?](/base/questions/agent-and-skill-category-names.md) |
| MCP hints | decision | `destructive` and `idempotent` on a Capability, and the rule on approval; the question is answered | [DEC-0004](/base/decisions/DEC-0004-destructive-and-idempotent-capabilities.md), [COCCE Domain Profile](/base/profile.md), [What do Unified.to's MCP server, Agent Skills and UTCP change for COCCE?](/base/questions/unified-mcp-agent-skills-utcp.md) |
| Approvals | addition | The two capabilities and what each connection grants | [Create a pull request](/base/capabilities/repo-pull-request-create.md), [Update a specification document](/base/capabilities/spec-document-update.md), [GitHub repository connection](/base/connections/github-repository.md), [Local shell connection](/base/connections/local-shell.md) |
| spec/ text | decision | `spec/` is rewritten short and publishes the action list | no concept (the choice governs the files of spec/, which are outside the bundle) |
| Deletions | confirmation | `okf/` and the five stub examples are removed | no concept (it carries out decision 8 of DEC-0001 on files outside the bundle) |
| CI lint | decision | The workflow checks out okf-builder at a pinned commit | [Validation policy](/base/policies/validation.md) |
