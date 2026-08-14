#!/usr/bin/env python3
"""Validate a paperclip.cad-release.v1 manifest and its local artifacts."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys


REQUIRED_GATES = {"requirements", "architecture", "cad", "dfam", "validation", "slicing", "release", "release_adversarial"}
HASH_RE = re.compile(r"^[0-9a-f]{64}$")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest")
    args = parser.parse_args()
    errors: list[str] = []
    try:
        manifest_path = Path(args.manifest).resolve()
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(json.dumps({"valid": False, "errors": [str(exc)]}, indent=2))
        return 2
    if not isinstance(data, dict) or data.get("schema") != "paperclip.cad-release.v1":
        errors.append("schema must be paperclip.cad-release.v1")
        data = data if isinstance(data, dict) else {}

    artifacts = data.get("artifacts")
    artifacts = artifacts if isinstance(artifacts, list) else []
    if not artifacts:
        errors.append("artifacts must be a nonempty array")
    seen_ids: set[str] = set()
    kinds: set[str] = set()
    checked_artifacts = []
    for index, item in enumerate(artifacts):
        if not isinstance(item, dict):
            errors.append(f"artifacts[{index}] must be an object")
            continue
        artifact_id, kind, raw_path = item.get("id"), item.get("kind"), item.get("path")
        if not isinstance(artifact_id, str) or not artifact_id:
            errors.append(f"artifacts[{index}].id is required")
        elif artifact_id in seen_ids:
            errors.append(f"duplicate artifact id {artifact_id}")
        else:
            seen_ids.add(artifact_id)
        if not isinstance(kind, str) or not kind:
            errors.append(f"artifacts[{index}].kind is required")
            continue
        kinds.add(kind)
        if not isinstance(raw_path, str) or not Path(raw_path).is_absolute():
            errors.append(f"artifacts[{index}].path must be absolute")
            continue
        path = Path(raw_path).resolve()
        if not path.is_file() or path.stat().st_size <= 0:
            errors.append(f"artifact missing or empty: {path}")
            continue
        expected = item.get("sha256")
        if not isinstance(expected, str) or not HASH_RE.fullmatch(expected):
            errors.append(f"artifact {artifact_id} has invalid sha256")
            continue
        actual = sha256(path)
        if actual != expected:
            errors.append(f"artifact {artifact_id} sha256 mismatch")
        if not isinstance(item.get("revision"), str) or not item.get("revision"):
            errors.append(f"artifact {artifact_id} revision is required")
        checked_artifacts.append({"id": artifact_id, "kind": kind, "path": str(path), "bytes": path.stat().st_size, "sha256": actual})
    for required_kind in ("parametric_source", "step"):
        if not any(item.get("kind") == required_kind and item.get("authoritative") is True for item in artifacts if isinstance(item, dict)):
            errors.append(f"authoritative {required_kind} artifact is required")

    requirements = data.get("requirements")
    if not isinstance(requirements, list) or not requirements:
        errors.append("requirements must be a nonempty array")
    else:
        for index, item in enumerate(requirements):
            if not isinstance(item, dict) or item.get("status") != "passed" or not item.get("id") or not item.get("evidence"):
                errors.append(f"requirements[{index}] must have id, passed status, and evidence")

    reviews = data.get("reviews")
    reviews = reviews if isinstance(reviews, list) else []
    by_gate = {item.get("gate"): item for item in reviews if isinstance(item, dict) and isinstance(item.get("gate"), str)}
    for gate in sorted(REQUIRED_GATES):
        review = by_gate.get(gate)
        if not review:
            errors.append(f"missing review gate: {gate}")
            continue
        status = review.get("status")
        if status == "not_applicable":
            if not review.get("rationale"):
                errors.append(f"gate {gate} requires rationale when not_applicable")
            continue
        if status != "passed":
            errors.append(f"gate {gate} is not passed")
        findings = review.get("open_findings")
        if not isinstance(findings, dict) or findings.get("critical") != 0 or findings.get("major") != 0:
            errors.append(f"gate {gate} has open or unreported Critical/Major findings")
        if not review.get("issue") or not review.get("reviewer"):
            errors.append(f"gate {gate} requires issue and reviewer")

    authority = data.get("authority")
    if not isinstance(authority, dict) or authority.get("technical_ready") is not True:
        errors.append("authority.technical_ready must be true")
    if isinstance(authority, dict):
        for field in ("print_authorized", "external_release_authorized"):
            if not isinstance(authority.get(field), bool):
                errors.append(f"authority.{field} must be boolean")

    project = data.get("project")
    if not isinstance(project, dict) or project.get("technical_status") != "technically_ready" or not project.get("root_issue") or not project.get("revision"):
        errors.append("project requires root_issue, revision, and technically_ready status")

    result = {
        "valid": not errors,
        "manifest": str(manifest_path),
        "manifest_sha256": sha256(manifest_path),
        "artifact_kinds": sorted(kinds),
        "artifacts_checked": checked_artifacts,
        "errors": errors,
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
