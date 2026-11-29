# OKF

OKF, the Open Knowledge Format, is the base of OKF-COCCE. It is Google's format, published under the Apache-2.0 license in [GoogleCloudPlatform/knowledge-catalog](https://github.com/GoogleCloudPlatform/knowledge-catalog/tree/main/okf). That repository is the specification. This page does not restate it.

## What COCCE takes from it

- A bundle is a directory of Markdown files, each with YAML frontmatter and a non-empty `type`.
- `index.md` and `log.md` are reserved files.
- Every COCCE concept is an OKF concept. A consumer that knows nothing of COCCE still reads the bundle.

## The version and the standard

COCCE is written for **OKF v0.2** and the **knowledge/3.0** standard of okf-builder ([OKF-STANDARD.md](https://github.com/jisequilla/j3r3-okf-builder/blob/main/standard/OKF-STANDARD.md)). The standard adds what COCCE relies on:

- the three layers of a bundle: `fragments/` for records, `base/` for knowledge, `projections/` for what is derived;
- the keys `generated`, `status`, `sources` and `verified`, with their fixed meaning;
- the Domain Profile, which lets a bundle declare its own types and have `okf-lint` check them.

COCCE is such a Domain Profile. See [COCCE](cocce.md).
