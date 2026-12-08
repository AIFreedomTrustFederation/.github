#!/usr/bin/env python3
"""Validate the federation repository catalog using only the standard library."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "federation.repositories.json"
EXPECTED_SCHEMA = "aift.repository-catalog.v1"
EXPECTED_AUTHORITY = "AIFreedomTrustFederation/.github"
ALLOWED_AUTHORITIES = {
    "canonical",
    "supporting",
    "incubating",
    "conceptual",
    "overlapping",
    "upstream-derived",
}


def fail(message: str) -> None:
    raise ValueError(message)


def reject_duplicate_keys(pairs: list[tuple[str, object]]) -> dict[str, object]:
    record: dict[str, object] = {}
    for key, value in pairs:
        if key in record:
            fail(f"duplicate JSON key: {key!r}")
        record[key] = value
    return record


def reject_non_json_constant(value: str) -> None:
    fail(f"non-standard JSON numeric constant: {value}")


def require_text(record: dict[str, object], field: str, name: str) -> str:
    value = record.get(field)
    if not isinstance(value, str) or not value.strip():
        fail(f"{name}: {field} must be a non-empty string")
    return value


def validate_capability_owners(data: dict, authorities: dict[str, str]) -> None:
    """Validate named implementation ownership, not operational readiness."""
    rules = data.get("rules", {})
    if not isinstance(rules, dict):
        fail("rules must be an object")
    if "capability_owners" not in data and rules.get("one_owner_per_capability") is not True:
        return  # compatible with older catalog fixtures
    records = data.get("capability_owners")
    if rules.get("one_owner_per_capability") is not True or not isinstance(records, list) or not records:
        fail("capability_owners requires a non-empty list and one_owner_per_capability")
    seen = set()
    for record in records:
        if not isinstance(record, dict) or set(record) != {
            "capability", "owner", "source_sha", "source_path"
        }:
            fail("capability owner record has unexpected fields")
        capability = record["capability"]
        if not isinstance(capability, str) or not re.fullmatch(
                r"[a-z][a-z0-9_]*(?:\.[a-z][a-z0-9_]*){1,5}", capability) or len(capability) > 120:
            fail("invalid scoped capability identifier")
        if capability in seen:
            fail(f"duplicate capability owner: {capability}")
        seen.add(capability)
        owner = record["owner"]
        if not isinstance(owner, str) or authorities.get(owner) != "canonical":
            fail(f"{capability}: owner must match an existing canonical repository")
        sha, path = record["source_sha"], record["source_path"]
        if not isinstance(sha, str) or not re.fullmatch(r"[0-9a-f]{40}", sha):
            fail(f"{capability}: source must be pinned to a full commit SHA")
        if (not isinstance(path, str) or len(path) > 240 or
                not re.fullmatch(r"[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*", path) or
                any(part in (".", "..") for part in path.split("/"))):
            fail(f"{capability}: invalid repository-relative source path")


def validate() -> int:
    data = json.loads(
        CATALOG.read_text(encoding="utf-8"),
        object_pairs_hook=reject_duplicate_keys,
        parse_constant=reject_non_json_constant
    )
    if data.get("schema") != EXPECTED_SCHEMA:
        fail(f"schema must be {EXPECTED_SCHEMA!r}")
    if data.get("authority") != EXPECTED_AUTHORITY:
        fail(f"authority must be {EXPECTED_AUTHORITY!r}")

    vocabulary = data.get("authority_vocabulary")
    if not isinstance(vocabulary, dict) or set(vocabulary) != ALLOWED_AUTHORITIES:
        fail("authority_vocabulary must define exactly the supported authority values")
    for authority_name in sorted(ALLOWED_AUTHORITIES):
        require_text(vocabulary, authority_name, "authority_vocabulary")

    repositories = data.get("repositories")
    if not isinstance(repositories, list) or not repositories:
        fail("repositories must be a non-empty list")

    seen_names: set[str] = set()
    seen_evidence: set[str] = set()
    authorities: dict[str, str] = {}
    upstream_count = 0
    for index, record in enumerate(repositories):
        if not isinstance(record, dict):
            fail(f"repositories[{index}] must be an object")
        name = require_text(record, "name", f"repositories[{index}]")
        # Validate the repository component before constructing its evidence URL.
        if name in {".", ".."} or not re.fullmatch(r"[A-Za-z0-9_.-]{1,100}", name):
            fail(f"repositories[{index}]: invalid GitHub repository name: {name!r}")
        identity = name.casefold()  # GitHub repository names are case-insensitive.
        if identity in seen_names:
            fail(f"duplicate repository name (case-insensitive): {name}")
        seen_names.add(identity)

        for field in ("layer", "role", "runtime"):
            require_text(record, field, name)
        authority = require_text(record, "authority", name)
        if authority not in ALLOWED_AUTHORITIES:
            fail(f"{name}: unsupported authority {authority!r}")
        authorities[name] = authority

        upstream = record.get("upstream")
        if authority == "upstream-derived":
            upstream_count += 1
            if not isinstance(upstream, str) or not upstream.strip():
                fail(f"{name}: upstream-derived entries require an upstream identifier")
        elif upstream is not None:
            fail(f"{name}: upstream is only valid for upstream-derived entries")

        evidence = record.get("evidence")
        if not isinstance(evidence, list) or not evidence:
            fail(f"{name}: evidence must be a non-empty list")
        canonical_url = f"https://github.com/AIFreedomTrustFederation/{name}"
        if canonical_url not in evidence:
            fail(f"{name}: evidence must include {canonical_url}")
        for url in evidence:
            if not isinstance(url, str):
                fail(f"{name}: evidence URLs must be strings")
            parsed = urlparse(url)
            if parsed.scheme != "https" or parsed.netloc != "github.com":
                fail(f"{name}: evidence must use an HTTPS github.com URL")
            if url in seen_evidence:
                fail(f"duplicate evidence URL: {url}")
            seen_evidence.add(url)

    validate_capability_owners(data, authorities)

    census = data.get("census")
    if not isinstance(census, dict) or census.get("organization") != "AIFreedomTrustFederation":
        fail("census.organization must identify AIFreedomTrustFederation")

    print(
        f"Validated {len(repositories)} federation repositories "
        f"({upstream_count} upstream-derived) in {CATALOG.name}."
    )
    return 0


if __name__ == "__main__":
    try:
        sys.exit(validate())
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"catalog validation failed: {error}", file=sys.stderr)
        sys.exit(1)
