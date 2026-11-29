import contextlib
import importlib.util
import io
import tempfile
import textwrap
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("validator", ROOT / "tools" / "validate-okf-cocce.py")
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)

CATEGORY = """
    type: Category
    id: compute
    category: compute
    objects: [compute_instance]
"""
OBJECT_TYPE = """
    type: ObjectType
    id: compute_instance
    category: compute
    object: instance
    object_type: compute_instance
    capabilities: [compute_instance_stop]
    integrations: [acme.cloud]
    states: [running, stopped]
"""
CAPABILITY = """
    type: Capability
    id: compute_instance_stop
    category: compute
    object: instance
    object_type: compute_instance
    action: stop
    capability: compute_instance_stop
    supported_by: [acme.cloud]
    allowed_connections: [acme-production]
    valid_in_states: [running]
"""
INTEGRATION = """
    type: Integration
    id: acme-cloud
    integration_type: acme.cloud
    categories: [compute]
    objects: [compute_instance]
    capabilities: [compute_instance_stop]
"""
CONNECTION = """
    type: Connection
    id: acme-production
    connection_id: acme-production
    integration_type: acme.cloud
    categories: [compute]
    permissions: [compute_instance_stop]
    requires_approval_for: [compute_instance_stop]
    secrets_manager: acme.cloud
"""
GOOD = {
    "base/categories/compute.md": CATEGORY,
    "base/objects/compute-instance.md": OBJECT_TYPE,
    "base/capabilities/compute-instance-stop.md": CAPABILITY,
    "base/integrations/acme-cloud.md": INTEGRATION,
    "base/connections/acme-production.md": CONNECTION,
}


class BundleCase(unittest.TestCase):
    def bundle(self, changes=None):
        """A bundle in a temporary directory: GOOD with `changes` applied (a value of None removes the file)."""
        files = {**GOOD, **(changes or {})}
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        for rel, frontmatter in files.items():
            if frontmatter is None:
                continue
            path = root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            text = frontmatter if frontmatter.startswith("RAW:") else "---\n" + textwrap.dedent(frontmatter).strip() + "\n---\n\nBody.\n"
            path.write_text(text.removeprefix("RAW:"), encoding="utf-8")
        return root

    def findings(self, changes=None, paths=None):
        return validator.validate(self.bundle(changes), paths)

    def assertFinding(self, findings, level, code, path, *words):
        for f in findings:
            if (f.level, f.code, f.path) == (level, code, path) and all(w in f.message for w in words):
                return
        self.fail(f"no {level} {code} at {path} with {words} in {[tuple(f) for f in findings]}")


class ReferenceTests(BundleCase):
    def test_a_bundle_whose_identifiers_all_resolve_has_no_finding(self):
        self.assertEqual(self.findings(), [])

    def test_a_permission_that_names_no_capability_is_a_warning(self):
        found = self.findings({"base/capabilities/compute-instance-stop.md": None})
        self.assertFinding(found, "WARN", "COCCE_UNRESOLVED", "base/connections/acme-production.md",
                           "permissions", "compute_instance_stop")
        self.assertFinding(found, "WARN", "COCCE_UNRESOLVED", "base/objects/compute-instance.md", "capabilities")
        self.assertTrue(all(f.level == "WARN" for f in found))

    def test_each_reference_field_is_resolved_against_its_own_type(self):
        cases = [
            ("base/categories/compute.md", CATEGORY.replace("[compute_instance]", "[compute_volume]"), "objects", "compute_volume"),
            ("base/objects/compute-instance.md", OBJECT_TYPE.replace("[acme.cloud]", "[other.cloud]"), "integrations", "other.cloud"),
            ("base/capabilities/compute-instance-stop.md", CAPABILITY.replace("[acme-production]", "[acme-staging]"), "allowed_connections", "acme-staging"),
            ("base/capabilities/compute-instance-stop.md", CAPABILITY.replace("supported_by: [acme.cloud]", "supported_by: [acme-cloud]"), "supported_by", "acme-cloud"),
            ("base/connections/acme-production.md", CONNECTION.replace("integration_type: acme.cloud", "integration_type: nowhere"), "integration_type", "nowhere"),
            ("base/connections/acme-production.md", CONNECTION.replace("categories: [compute]", "categories: [compute, ci]"), "categories", "ci"),
            ("base/connections/acme-production.md", CONNECTION.replace("secrets_manager: acme.cloud", "secrets_manager: vault"), "secrets_manager", "vault"),
            ("base/connections/acme-production.md", CONNECTION.replace("requires_approval_for: [compute_instance_stop]", "requires_approval_for: [compute_instance_start]"), "requires_approval_for", "compute_instance_start"),
        ]
        for path, text, field, identifier in cases:
            with self.subTest(field=field):
                self.assertFinding(self.findings({path: text}), "WARN", "COCCE_UNRESOLVED", path, field, identifier)

    def test_an_event_fragment_is_checked_like_any_cocce_concept(self):
        event = """
            type: Event
            event_type: state_change
            event_id: 20261129T000000Z-stop
            category: compute
            object_type: compute_instance
            event_status: success
            capability: compute_instance_start
            connection_id: acme-production
        """
        found = self.findings({"fragments/2026-11-29-stop.md": event})
        self.assertEqual(len(found), 1)
        self.assertFinding(found, "WARN", "COCCE_UNRESOLVED", "fragments/2026-11-29-stop.md", "capability", "compute_instance_start")

    def test_a_list_field_given_one_value_is_reported_and_still_resolved(self):
        found = self.findings({"base/connections/acme-production.md": CONNECTION.replace("categories: [compute]", "categories: compute")})
        self.assertEqual(len(found), 1)
        self.assertFinding(found, "WARN", "COCCE_NOT_A_LIST", "base/connections/acme-production.md", "categories")

    def test_reserved_files_plain_files_and_other_types_are_ignored(self):
        found = self.findings({
            "index.md": "RAW:# Index\n",
            "log.md": "RAW:# Log\n",
            "base/notes.md": "RAW:No frontmatter here.\n",
            "base/policies/secrets.md": "type: Policy\ncategory: nowhere\n",
            "projections/site/compute.md": CATEGORY,
        })
        self.assertEqual(found, [])


class NamingTests(BundleCase):
    def test_an_object_type_is_its_category_and_object(self):
        text = OBJECT_TYPE.replace("object_type: compute_instance", "object_type: infra_instance").replace("id: compute_instance", "id: infra_instance")
        found = self.findings({"base/objects/compute-instance.md": None, "base/objects/infra-instance.md": text})
        self.assertFinding(found, "ERROR", "COCCE_NAMING", "base/objects/infra-instance.md", "infra_instance", "compute_instance")

    def test_a_capability_is_its_object_type_and_action(self):
        text = CAPABILITY.replace("action: stop", "action: halt")
        found = self.findings({"base/capabilities/compute-instance-stop.md": text})
        self.assertFinding(found, "ERROR", "COCCE_NAMING", "base/capabilities/compute-instance-stop.md", "compute_instance_halt")

    def test_an_identifier_is_lower_snake_case(self):
        text = CATEGORY.replace("category: compute", "category: Compute").replace("id: compute", "id: Compute")
        found = self.findings({"base/categories/compute.md": text})
        self.assertFinding(found, "ERROR", "COCCE_NAMING", "base/categories/compute.md", "Compute", "lower snake case")

    def test_id_repeats_the_identifier(self):
        found = self.findings({"base/capabilities/compute-instance-stop.md": CAPABILITY.replace("id: compute_instance_stop", "id: stop")})
        self.assertFinding(found, "ERROR", "COCCE_NAMING", "base/capabilities/compute-instance-stop.md", "id", "stop")

    def test_a_file_is_named_after_its_identifier_in_kebab_case(self):
        found = self.findings({"base/capabilities/compute-instance-stop.md": None, "base/capabilities/stop-instance.md": CAPABILITY})
        self.assertFinding(found, "ERROR", "COCCE_FILE_NAME", "base/capabilities/stop-instance.md", "compute-instance-stop.md")
        found = self.findings({"base/connections/acme-production.md": None, "base/connections/acme.md": CONNECTION})
        self.assertFinding(found, "ERROR", "COCCE_FILE_NAME", "base/connections/acme.md", "acme-production.md")

    def test_an_integration_file_may_have_any_name(self):
        self.assertEqual(self.findings({"base/integrations/acme-cloud.md": None, "base/integrations/acme.md": INTEGRATION}), [])

    def test_two_concepts_with_one_identifier_are_an_error(self):
        found = self.findings({"base/capabilities/copy/compute-instance-stop.md": CAPABILITY})
        self.assertFinding(found, "ERROR", "COCCE_DUPLICATE", "base/capabilities/copy/compute-instance-stop.md",
                           "compute_instance_stop", "base/capabilities/compute-instance-stop.md")

    def test_an_object_shares_its_type_identifier_without_being_a_duplicate(self):
        instance = """
            type: Object
            id: web-1
            category: compute
            object: instance
            object_type: compute_instance
            object_id: i-123
            connections: [acme-production]
            capabilities: [compute_instance_stop]
        """
        self.assertEqual(self.findings({"base/objects/web-1.md": instance}), [])


class StateTests(BundleCase):
    def test_a_capability_is_valid_only_in_states_of_its_object_type(self):
        text = CAPABILITY.replace("valid_in_states: [running]", "valid_in_states: [running, paused]")
        found = self.findings({"base/capabilities/compute-instance-stop.md": text})
        self.assertEqual(len(found), 1)
        self.assertFinding(found, "ERROR", "COCCE_STATE", "base/capabilities/compute-instance-stop.md", "paused", "compute_instance")

    def test_states_of_a_type_that_declares_none_are_an_error(self):
        found = self.findings({"base/objects/compute-instance.md": OBJECT_TYPE.replace("states: [running, stopped]", "")})
        self.assertFinding(found, "ERROR", "COCCE_STATE", "base/capabilities/compute-instance-stop.md", "running", "declares no states")


class CommandLineTests(BundleCase):
    def run_main(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            code = validator.main(list(argv))
        return code, out.getvalue()

    def test_a_clean_bundle_exits_zero(self):
        code, out = self.run_main("--bundle", str(self.bundle()))
        self.assertEqual(code, 0)
        self.assertIn("0 errors, 0 warnings", out)

    def test_a_warning_fails_only_with_strict(self):
        bundle = self.bundle({"base/capabilities/compute-instance-stop.md": None})
        code, out = self.run_main("--bundle", str(bundle))
        self.assertEqual(code, 0)
        self.assertIn("WARN COCCE_UNRESOLVED base/connections/acme-production.md", out)
        self.assertEqual(self.run_main("--bundle", str(bundle), "--strict")[0], 1)

    def test_an_error_exits_one(self):
        bundle = self.bundle({"base/capabilities/compute-instance-stop.md": CAPABILITY.replace("action: stop", "action: halt")})
        code, out = self.run_main("--bundle", str(bundle))
        self.assertEqual(code, 1)
        self.assertIn("ERROR COCCE_NAMING", out)

    def test_paths_limit_what_is_reported_and_not_what_is_resolved(self):
        bundle = self.bundle({"base/capabilities/compute-instance-stop.md": None})
        found = validator.validate(bundle, ["base/categories/compute.md", "base/integrations/acme-cloud.md"])
        self.assertEqual([f.path for f in found], ["base/integrations/acme-cloud.md"])
        self.assertEqual(validator.validate(self.bundle(), ["base/connections/acme-production.md"]), [])

    def test_a_directory_that_is_no_bundle_is_a_usage_error(self):
        code, out = self.run_main("--bundle", str(Path(self.bundle()) / "missing"))
        self.assertEqual(code, 2)


EXAMPLE = ROOT / "examples" / "compute" / "knowledge"
# what a copy of the profile shares with the original: everything lint enforces
PROFILE_KEYS = ["extends", "types", "families", "forbidden", "fixed", "by_type", "rules", "questions", "aliases"]


def profile_of(bundle):
    return validator.read_frontmatter(bundle / "base" / "profile.md")


class RepositoryTests(unittest.TestCase):
    def test_the_bundle_of_this_repository_has_no_finding(self):
        self.assertEqual(validator.validate(ROOT / "knowledge"), [])

    def test_the_compute_example_has_no_finding(self):
        self.assertEqual(validator.validate(EXAMPLE), [])

    def test_the_compute_example_uses_the_twelve_compute_object_types(self):
        types = {c.fields["object_type"] for c in validator.read_concepts(EXAMPLE) if c.type == "ObjectType"}
        self.assertEqual(types, {"compute_" + o for o in (
            "instance template gputype region volume snapshot usage key service deployment domain envvar").split()})

    def test_each_profile_declares_the_validator_by_its_path_from_the_bundle_root(self):
        for bundle, path in [(ROOT / "knowledge", "../tools"), (EXAMPLE, "../../../tools")]:
            with self.subTest(bundle=bundle.relative_to(ROOT).as_posix()):
                commands = [v["command"] for v in profile_of(bundle)["validator"]]
                self.assertEqual(commands, [f"python3 {path}/validate-okf-cocce.py --strict"])
                self.assertTrue((bundle / path / "validate-okf-cocce.py").is_file())

    def test_the_example_profile_is_a_copy_of_the_cocce_profile(self):
        original, copy = profile_of(ROOT / "knowledge"), profile_of(EXAMPLE)
        for key in PROFILE_KEYS:
            with self.subTest(key=key):
                self.assertEqual(copy[key], original[key])
        strip = lambda vs: [{k: v for k, v in x.items() if k != "command"} for x in vs]
        self.assertEqual(strip(copy["validator"]), strip(original["validator"]))

    def test_the_validator_reports_every_field_the_profile_declares_as_a_reference(self):
        """A reference field added to the profile is added to the validator too."""
        declared = {t: set(d["fields"]) for t, d in profile_of(ROOT / "knowledge")["types"].items()}
        for type_name, fields in validator.REFERENCES.items():
            with self.subTest(type=type_name):
                self.assertLessEqual(set(fields), declared[type_name])


if __name__ == "__main__":
    unittest.main()
