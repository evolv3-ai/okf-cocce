# OKF-COCCE specification

Version: 0.2.0

OKF-COCCE is an operational vocabulary on top of the Open Knowledge Format (OKF). It tells an agent what it may act on, through which connection, and what evidence to log.

```text
category -> object -> capability -> connection -> event
```

## Where the specification lives

The checked form of COCCE is its Domain Profile, [`knowledge/base/profile.md`](../knowledge/base/profile.md). It declares every type, field, allowed value and rule, and `okf-lint` enforces it. These pages explain the profile and do not repeat it. Where a page and the profile differ, the profile is right.

| Page | What it covers |
|---|---|
| [OKF](okf.md) | The base format and the standard this repository follows |
| [COCCE](cocce.md) | The model, the seven types, identifiers and the safety fields |
| [Actions](actions.md) | The standard action vocabulary |
| [Conformance](conformance.md) | What a bundle and an agent must do, and how to adopt COCCE |
| [Versioning](versioning.md) | How COCCE changes, and what changed since v0.1 |

Each choice in the profile has a decision that explains it, under [`knowledge/base/decisions/`](../knowledge/base/decisions/index.md).

## Before acting

An agent answers five questions from the bundle before it acts:

1. What category is the task in?
2. What object does it touch?
3. What capability is requested?
4. Which connection can perform it?
5. What event must be logged?

A question the bundle cannot answer is a gap. The agent reports the gap and does not guess.

## Credits

- **OKF** is the Open Knowledge Format, published by Google under the Apache-2.0 license. This repository does not copy it: see [OKF](okf.md).
- **The COCCE model** follows the design of [Unified.to](https://unified.to)'s API: an integration category, its objects, a read or write permission on each object, a connection as one authentication of an integration, and a log of API calls and webhooks. COCCE's `compute` and `genai` categories use Unified.to's object names. COCCE is not affiliated with Unified.to.
- The bundle follows the knowledge/3.0 standard of [okf-builder](https://github.com/jisequilla/j3r3-okf-builder), whose `okf-lint` checks it.

## License

MIT, for this repository's own text and code.
