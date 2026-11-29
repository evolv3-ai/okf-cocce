# Conformance

## A bundle

A bundle conforms to OKF-COCCE when both checks pass on it:

1. **`okf-lint --strict`**, with the COCCE Domain Profile in force at `base/profile.md`: no error and no warning. Lint checks each concept on its own: required fields, allowed values, field types, the directory of each type, the three safety rules, and that no file holds a credential.
2. **The validator**, `tools/validate-okf-cocce.py --strict`. It checks the concepts against each other.

| Code | Level | The validator reports |
|---|---|---|
| `COCCE_UNRESOLVED` | warning | An identifier that names no concept of the bundle |
| `COCCE_NOT_A_LIST` | warning | A list field that holds a single value |
| `COCCE_NAMING` | error | An identifier outside the grammar, or an `id` that differs from it |
| `COCCE_FILE_NAME` | error | A file not named after its identifier in kebab-case |
| `COCCE_DUPLICATE` | error | One identifier defined by two concepts |
| `COCCE_STATE` | error | A capability valid in a state its object type does not list |

Without `--strict` a warning does not fail the run. A bundle still being written can name a concept before the concept exists; a published one cannot.

`okf-lint --run-validators` runs both checks at once, since the profile declares the validator.

## An agent

An agent that uses a COCCE bundle:

- MUST treat a capability as a description and never as a grant.
- MUST check that the connection it selects lists the capability in `permissions`.
- MUST ask for approval when the capability states `requires_approval: true` or the connection lists it in `requires_approval_for`.
- MUST read an object's present state through the connection and act only in one of the capability's `valid_in_states`.
- MUST treat an `access` of `unknown` as restricted.
- MUST NOT write a secret value into the bundle or into an event.
- SHOULD log the events the capability lists in `required_events`.
- SHOULD report what the bundle does not say instead of guessing.

## Adopting COCCE in another repository

1. Create a knowledge/3.0 bundle with okf-builder's `okf-init`.
2. Copy [`knowledge/base/profile.md`](../knowledge/base/profile.md) to the bundle's `base/profile.md`. Lint reads a Domain Profile only from the bundle's own repository, never from a URL.
3. Copy [`tools/validate-okf-cocce.py`](../tools/validate-okf-cocce.py), and set the validator's `command` in the copied profile to the path from the bundle root to it.
4. Write the categories, object types, capabilities, integrations and connections the repository works with.

The [compute example](../examples/compute/knowledge/index.md) is a bundle set up this way.
