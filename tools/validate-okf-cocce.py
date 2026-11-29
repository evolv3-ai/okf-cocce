#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = ["pyyaml"]
# ///
"""Check what okf-lint cannot check in a bundle that declares the COCCE Domain Profile.

okf-lint checks each concept on its own: its fields, their types and allowed values.
This validator checks the concepts against each other:

  COCCE_UNRESOLVED   an identifier that names no concept of the bundle (warning)
  COCCE_NOT_A_LIST   a list field that holds a single value (warning)
  COCCE_NAMING       an identifier outside the grammar: lower snake case,
                     object_type = <category>_<object>,
                     capability = <object_type>_<action>, id = the identifier (error)
  COCCE_FILE_NAME    a file not named after its identifier in kebab-case (error)
  COCCE_DUPLICATE    one identifier defined by two concepts (error)
  COCCE_STATE        a capability valid in a state its object type does not list (error)

Usage:
    validate-okf-cocce.py [--bundle DIR] [--strict] [PATH ...]

The bundle is the current directory unless --bundle names it. Every concept of
the bundle is read; findings are reported for the PATHs (relative to the bundle
root), or for every concept when none is given. okf-lint --run-validators runs
it that way: from the bundle root, with the paths of the COCCE concepts.

Exit status: 0 when there is no error, 1 when there is one, 2 when the bundle
cannot be read. --strict counts warnings as errors.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import NamedTuple

import yaml

RESERVED = {"index.md", "log.md"}
SKIPPED_DIRS = {"projections", ".git", "node_modules", ".venv"}
SNAKE = re.compile(r"[a-z][a-z0-9]*(_[a-z0-9]+)*")

# type -> the field that holds the identifier other concepts refer to it by
IDENTIFIER = {
    "Category": "category",
    "ObjectType": "object_type",
    "Capability": "capability",
    "Integration": "integration_type",
    "Connection": "connection_id",
}
# types whose file is named after the identifier, each underscore written as a hyphen
NAMED_AFTER_IDENTIFIER = {"Category", "ObjectType", "Capability", "Connection"}
# types whose `id` repeats the identifier
ID_IS_IDENTIFIER = {"Category", "ObjectType", "Capability", "Connection"}

# type -> { field: (the type its values name, whether it is a list) }
REFERENCES = {
    "Category": {"objects": ("ObjectType", True)},
    "ObjectType": {
        "category": ("Category", False),
        "capabilities": ("Capability", True),
        "integrations": ("Integration", True),
    },
    "Object": {
        "category": ("Category", False),
        "object_type": ("ObjectType", False),
        "connections": ("Connection", True),
        "capabilities": ("Capability", True),
    },
    "Capability": {
        "category": ("Category", False),
        "object_type": ("ObjectType", False),
        "supported_by": ("Integration", True),
        "allowed_connections": ("Connection", True),
    },
    "Integration": {
        "categories": ("Category", True),
        "objects": ("ObjectType", True),
        "capabilities": ("Capability", True),
    },
    "Connection": {
        "integration_type": ("Integration", False),
        "categories": ("Category", True),
        "permissions": ("Capability", True),
        "requires_approval_for": ("Capability", True),
        "secrets_manager": ("Integration", False),
    },
    "Event": {
        "category": ("Category", False),
        "object_type": ("ObjectType", False),
        "capability": ("Capability", False),
        "connection_id": ("Connection", False),
        "integration_type": ("Integration", False),
    },
}
LIST_FIELDS = {"states": "ObjectType", "valid_in_states": "Capability"}


class Finding(NamedTuple):
    level: str  # ERROR or WARN
    code: str
    path: str  # from the bundle root
    message: str


class Concept(NamedTuple):
    path: str  # from the bundle root
    type: str
    fields: dict


def read_frontmatter(path: Path):
    """The frontmatter of a Markdown file as a dict, or None when it has none or it cannot be parsed
    (okf-lint reports those)."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    try:
        data = yaml.safe_load(text[3:end])
    except yaml.YAMLError:
        return None
    return data if isinstance(data, dict) else None


def read_concepts(bundle: Path) -> list[Concept]:
    """Every COCCE concept of the bundle, in path order. Reserved files, projections and files of other
    types are left out."""
    concepts = []
    for path in sorted(bundle.rglob("*.md")):
        rel = path.relative_to(bundle)
        if path.name in RESERVED or SKIPPED_DIRS.intersection(rel.parts):
            continue
        fields = read_frontmatter(path)
        if fields and fields.get("type") in REFERENCES:
            concepts.append(Concept(rel.as_posix(), fields["type"], fields))
    return concepts


def as_list(value) -> list:
    if value is None:
        return []
    return list(value) if isinstance(value, list) else [value]


def text(value) -> str:
    """A YAML scalar as the identifier it was written as: YAML reads `true` and `1` as other types."""
    if isinstance(value, bool):
        return str(value).lower()
    return str(value)


def kebab(identifier: str) -> str:
    return identifier.replace("_", "-")


def check_naming(c: Concept) -> list[Finding]:
    out = []
    f = c.fields

    def naming(message):
        out.append(Finding("ERROR", "COCCE_NAMING", c.path, message))

    snake_fields = {
        "Category": ["category"],
        "ObjectType": ["category", "object", "object_type"],
        "Object": ["category", "object", "object_type"],
        "Capability": ["category", "object", "object_type", "action", "capability"],
    }.get(c.type, [])
    for name in snake_fields:
        if f.get(name) is not None and not SNAKE.fullmatch(text(f[name])):
            naming(f"{name}: '{text(f[name])}' is not lower snake case")

    if c.type in ("ObjectType", "Object", "Capability") and all(f.get(k) is not None for k in ("category", "object", "object_type")):
        expected = f"{text(f['category'])}_{text(f['object'])}"
        if text(f["object_type"]) != expected:
            naming(f"object_type: '{text(f['object_type'])}' is not <category>_<object>, '{expected}'")
    if c.type == "Capability" and all(f.get(k) is not None for k in ("object_type", "action", "capability")):
        expected = f"{text(f['object_type'])}_{text(f['action'])}"
        if text(f["capability"]) != expected:
            naming(f"capability: '{text(f['capability'])}' is not <object_type>_<action>, '{expected}'")

    identifier = f.get(IDENTIFIER.get(c.type, ""))
    if identifier is None:
        return out  # a missing required field is okf-lint's finding
    identifier = text(identifier)
    if c.type in ID_IS_IDENTIFIER and f.get("id") is not None and text(f["id"]) != identifier:
        naming(f"id: '{text(f['id'])}' is not the {IDENTIFIER[c.type]}, '{identifier}'")
    if c.type in NAMED_AFTER_IDENTIFIER:
        expected = kebab(identifier) + ".md"
        if Path(c.path).name != expected:
            out.append(Finding("ERROR", "COCCE_FILE_NAME", c.path,
                               f"the file of {IDENTIFIER[c.type]} '{identifier}' is named '{expected}'"))
    return out


def validate(bundle: Path, paths: list[str] | None = None) -> list[Finding]:
    """The findings of a bundle, in path order: those of the concepts at `paths`, or of every concept."""
    concepts = read_concepts(Path(bundle))
    findings: list[Finding] = []

    # identifier -> the concept that defines it, per type
    defined: dict[str, dict[str, Concept]] = {t: {} for t in IDENTIFIER}
    for c in concepts:
        key = IDENTIFIER.get(c.type)
        if key is None or c.fields.get(key) is None:
            continue
        identifier = text(c.fields[key])
        first = defined[c.type].setdefault(identifier, c)
        if first is not c:
            findings.append(Finding("ERROR", "COCCE_DUPLICATE", c.path,
                                    f"{key} '{identifier}' is already defined by {first.path}"))

    for c in concepts:
        findings += check_naming(c)
        for name, (target, is_list) in REFERENCES[c.type].items():
            value = c.fields.get(name)
            if value is None:
                continue
            if is_list and not isinstance(value, list):
                findings.append(Finding("WARN", "COCCE_NOT_A_LIST", c.path,
                                        f"{name}: a list is expected, and '{text(value)}' is a single value"))
            for item in as_list(value):
                if text(item) not in defined[target]:
                    findings.append(Finding("WARN", "COCCE_UNRESOLVED", c.path,
                                            f"{name}: '{text(item)}' names no {target} of the bundle"))
        for name, owner in LIST_FIELDS.items():
            value = c.fields.get(name)
            if c.type == owner and value is not None and not isinstance(value, list):
                findings.append(Finding("WARN", "COCCE_NOT_A_LIST", c.path,
                                        f"{name}: a list is expected, and '{text(value)}' is a single value"))
        if c.type == "Capability" and c.fields.get("valid_in_states") is not None:
            object_type = defined["ObjectType"].get(text(c.fields.get("object_type")))
            if object_type is not None:
                states = [text(s) for s in as_list(object_type.fields.get("states"))]
                for state in as_list(c.fields["valid_in_states"]):
                    if not states:
                        findings.append(Finding("ERROR", "COCCE_STATE", c.path,
                                                f"valid_in_states: '{text(state)}', and {text(c.fields['object_type'])} declares no states"))
                    elif text(state) not in states:
                        findings.append(Finding("ERROR", "COCCE_STATE", c.path,
                                                f"valid_in_states: '{text(state)}' is not a state of {text(c.fields['object_type'])} ({', '.join(states)})"))

    if paths:
        wanted = {Path(p).as_posix().lstrip("./") for p in paths}
        findings = [f for f in findings if f.path in wanted]
    return sorted(findings, key=lambda f: (f.path, f.level, f.code, f.message))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check what okf-lint cannot check in a COCCE bundle.")
    parser.add_argument("--bundle", default=".", help="the bundle root (default: the current directory)")
    parser.add_argument("--strict", action="store_true", help="count warnings as errors")
    parser.add_argument("paths", nargs="*", help="concepts to report on, from the bundle root (default: all)")
    args = parser.parse_args(argv)

    bundle = Path(args.bundle)
    if not bundle.is_dir():
        print(f"{bundle}: not a directory", file=sys.stderr)
        return 2
    findings = validate(bundle, args.paths)
    for f in findings:
        print(f"{f.level} {f.code} {f.path}: {f.message}")
    errors = sum(f.level == "ERROR" for f in findings)
    warnings = len(findings) - errors
    print(f"COCCE validation: {errors} errors, {warnings} warnings")
    return 1 if errors or (args.strict and warnings) else 0


if __name__ == "__main__":
    raise SystemExit(main())
