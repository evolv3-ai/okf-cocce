# Agent entrypoint

This repository is the canonical source of OKF-COCCE. Its knowledge is an OKF bundle in `knowledge/`, which follows the knowledge/3.0 standard of okf-builder.

Before making changes, read in order:

1. [knowledge/index.md](knowledge/index.md)
2. [knowledge/base/profile.md](knowledge/base/profile.md), the COCCE Domain Profile
3. [knowledge/base/decisions/](knowledge/base/decisions/index.md), the decisions behind it
4. [knowledge/base/playbooks/maintain-repo.md](knowledge/base/playbooks/maintain-repo.md)

## Rules

1. An accepted decision is never edited. A change is a new decision that supersedes it or builds on it.
2. A fragment under `knowledge/fragments/` is not changed after capture.
3. A change to the profile is made in `knowledge/base/profile.md`, with its decision, and copied to `examples/compute/knowledge/base/profile.md`. The tests fail when the two differ.
4. `spec/` explains the profile. Do not state a requirement there that the profile or a decision does not carry.
5. No file holds a secret value. A connection names its secrets by reference in `secret_refs`.
6. Do not add `verified: human:` to a concept. Only the person's own recorded answer does that.

## Before finishing

With a checkout of okf-builder beside this repository:

```sh
S=../okf-builder/plugin/okf-builder/skills/okf-standard/scripts
uv run $S/okf_index.py knowledge
uv run $S/okf_lint.py knowledge --strict --run-validators
uv run $S/okf_lint.py examples/compute/knowledge --strict --run-validators
python3 -B -m unittest discover -s tests
```

Each lint run ends at 0 errors and 0 warnings, and every test passes.
