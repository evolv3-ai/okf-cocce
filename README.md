# OKF-COCCE

OKF-COCCE is an operational vocabulary on top of the Open Knowledge Format (OKF). A repository describes, in plain Markdown, what an agent may act on, through which connection, and what evidence to log:

```text
category -> object -> capability -> connection -> event
```

Before acting, an agent reads the bundle to answer: what domain is this, what resource is touched, what action is requested, what connection can perform it, and what must be logged. The bundle grants nothing by itself. It tells the agent what to check and whom to ask.

## What is here

| Path | What it is |
|---|---|
| [`knowledge/`](knowledge/index.md) | This repository's own bundle. It holds the COCCE Domain Profile, [`knowledge/base/profile.md`](knowledge/base/profile.md), which is the checked form of the specification, and the decisions behind it |
| [`spec/`](spec/index.md) | The specification explained: the model, the actions, conformance and versioning |
| [`examples/compute/`](examples/compute/knowledge/index.md) | A worked bundle for cloud compute: twelve object types, nine capabilities, two connections and an event |
| [`tools/validate-okf-cocce.py`](tools/validate-okf-cocce.py) | The validator, for what lint cannot check: that identifiers name concepts, the naming grammar, and states |
| `tests/` | The validator's tests |

## Check a bundle

COCCE is a Domain Profile of the knowledge/3.0 standard, so [okf-builder](https://github.com/jisequilla/j3r3-okf-builder)'s `okf-lint` checks it. With a checkout of okf-builder beside this repository:

```sh
S=../okf-builder/plugin/okf-builder/skills/okf-standard/scripts
uv run $S/okf_lint.py knowledge --strict --run-validators
uv run $S/okf_lint.py examples/compute/knowledge --strict --run-validators
python3 -B -m unittest discover -s tests
```

`--run-validators` also runs the validator. It needs Python 3.9 or later and PyYAML. To run the validator alone:

```sh
python3 tools/validate-okf-cocce.py --bundle knowledge --strict
```

To use COCCE in another repository, see [Conformance](spec/conformance.md#adopting-cocce-in-another-repository).

## Credits

- OKF is Google's [Open Knowledge Format](https://github.com/GoogleCloudPlatform/knowledge-catalog/tree/main/okf), published under the Apache-2.0 license. This repository builds on it and does not copy it.
- The COCCE model follows the design of [Unified.to](https://unified.to)'s API, and its `compute` and `genai` categories use Unified.to's object names. COCCE is not affiliated with Unified.to.
- The bundle follows the knowledge/3.0 standard of [okf-builder](https://github.com/jisequilla/j3r3-okf-builder).

## License

MIT.
