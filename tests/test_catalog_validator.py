"""Regression tests for GitHub repository identity validation."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

VALIDATOR = Path(__file__).resolve().parents[1] / "scripts" / "validate_repository_catalog.py"


def entry(name, authority="canonical"):
    record = {
        "name": name,
        "layer": "control",
        "role": "test fixture",
        "runtime": "Go",
        "authority": authority,
        "evidence": [f"https://github.com/AIFreedomTrustFederation/{name}"],
    }
    if authority == "upstream-derived":
        record["upstream"] = "example/upstream"
    return record


def catalog(names):
    return {
        "schema": "aift.repository-catalog.v1",
        "authority": "AIFreedomTrustFederation/.github",
        "authority_vocabulary": {k: k for k in (
            "canonical", "supporting", "incubating", "conceptual",
            "overlapping", "upstream-derived")},
        "repositories": [entry(name) for name in names],
        "census": {"organization": "AIFreedomTrustFederation"},
    }


class CatalogIdentityTests(unittest.TestCase):
    def validate(self, names):
        return self.validate_payload(json.dumps(catalog(names)))

    def validate_payload(self, payload):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "scripts").mkdir()
            (root / "scripts" / "validate_repository_catalog.py").write_bytes(VALIDATOR.read_bytes())
            (root / "federation.repositories.json").write_text(payload)
            return subprocess.run(
                [sys.executable, str(root / "scripts" / "validate_repository_catalog.py")],
                capture_output=True, text=True, check=False,
            )

    def test_distinct_repositories_pass(self):
        self.assertEqual(self.validate(["AIFT-OS", "AIFT-Forge"]).returncode, 0)

    def test_single_repository_passes(self):
        self.assertEqual(self.validate(["AIFT-OS"]).returncode, 0)

    def test_exact_duplicate_rejected(self):
        result = self.validate(["AIFT-OS", "AIFT-OS"])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("duplicate repository name", result.stderr)


    def test_invalid_repository_names_rejected(self):
        for name in ("../outside", "AIFT-OS?tab=readme", "AIFT-OS#readme", "AIFT/OS", "AIFT%2FOS", "AIFT OS", ".", "..", "x" * 101):
            with self.subTest(name=name):
                result = self.validate([name])
                self.assertNotEqual(result.returncode, 0, f"invalid repository name accepted: {name!r}")
                self.assertIn("invalid GitHub repository name", result.stderr)

    def test_nonstandard_json_numeric_literals_rejected(self):
        valid = json.dumps(catalog(["AIFT-OS"]))
        for literal in ("NaN", "Infinity", "-Infinity"):
            with self.subTest(literal=literal):
                payload = valid.replace('"census": {', f'"non_standard": {literal}, "census": {{')
                result = self.validate_payload(payload)
                self.assertNotEqual(result.returncode, 0, result.stdout)
                self.assertIn("non-standard JSON numeric constant", result.stderr)

    def test_valid_dotted_repository_names_pass(self):
        result = self.validate([".github", "www.aifreedomtrust.com", "c-848263", "aift_runtime"])
        self.assertEqual(result.returncode, 0, result.stderr)

    def ownership_fixture(self):
        payload = catalog(["AIFT-OS", "AIFT-Forge"])
        payload["rules"] = {"one_owner_per_capability": True}
        payload["capability_owners"] = [{
            "capability": "federation.automation_queue", "owner": "AIFT-OS",
            "source_sha": "a" * 40, "source_path": "federation_automation/core.py",
        }]
        return payload

    def test_scoped_owner_is_validated_in_existing_catalog(self):
        result = self.validate_payload(json.dumps(self.ownership_fixture()))
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_duplicate_and_noncanonical_owners_fail(self):
        payload = self.ownership_fixture()
        payload["capability_owners"].append(dict(payload["capability_owners"][0], owner="AIFT-Forge"))
        result = self.validate_payload(json.dumps(payload))
        self.assertIn("duplicate capability owner", result.stderr)
        self.assertNotEqual(result.returncode, 0)
        for authority in ("incubating", "conceptual", "supporting"):
            payload = self.ownership_fixture()
            payload["repositories"][0]["authority"] = authority
            result = self.validate_payload(json.dumps(payload))
            self.assertIn("existing canonical repository", result.stderr)
            self.assertNotEqual(result.returncode, 0)

    def test_unpinned_ambiguous_or_executable_owner_fields_fail(self):
        for change in ({"owner": "aift-os"}, {"owner": "unknown"}, {"source_sha": "main"},
                       {"source_path": "../outside"}, {"source_path": "https://example.invalid"},
                       {"capability": "verify"}, {"command": "arbitrary"}, {"executionAuthorized": True}):
            with self.subTest(change=change):
                payload = self.ownership_fixture()
                payload["capability_owners"][0].update(change)
                self.assertNotEqual(self.validate_payload(json.dumps(payload)).returncode, 0)
        payload = self.ownership_fixture()
        del payload["capability_owners"]
        self.assertNotEqual(self.validate_payload(json.dumps(payload)).returncode, 0)

    def test_case_alias_rejected(self):
        result = self.validate(["AIFT-OS", "aift-os"])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("duplicate repository name", result.stderr)


if __name__ == "__main__":
    unittest.main()
