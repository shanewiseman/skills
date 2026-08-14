#!/usr/bin/env python3
"""Validate paperclip.cad-intake.v1 JSON and render a root-issue body."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys


class IntakeError(ValueError):
    pass


LIST_FIELDS = (
    "constraints",
    "assumptions",
    "open_questions",
    "research_questions",
    "authority_boundaries",
)


def require_text(value: object, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise IntakeError(f"{label} must be a nonempty string")
    return value.strip()


def require_text_list(data: dict[str, object], key: str) -> list[str]:
    value = data.get(key, [])
    if not isinstance(value, list):
        raise IntakeError(f"{key} must be an array")
    return [require_text(item, f"{key}[]") for item in value]


def require_records(data: dict[str, object], key: str, fields: tuple[str, ...]) -> list[dict[str, str]]:
    value = data.get(key)
    if not isinstance(value, list) or not value:
        raise IntakeError(f"{key} must be a nonempty array")
    records: list[dict[str, str]] = []
    ids: set[str] = set()
    for index, item in enumerate(value):
        if not isinstance(item, dict):
            raise IntakeError(f"{key}[{index}] must be an object")
        record = {field: require_text(item.get(field), f"{key}[{index}].{field}") for field in fields}
        record_id = record.get("id")
        if record_id and record_id in ids:
            raise IntakeError(f"duplicate {key} id: {record_id}")
        if record_id:
            ids.add(record_id)
        records.append(record)
    return records


def bullets(items: list[str], empty: str = "- None recorded") -> str:
    return "\n".join(f"- {item}" for item in items) if items else empty


def render(data: dict[str, object], source_hash: str) -> str:
    if data.get("schema") != "paperclip.cad-intake.v1":
        raise IntakeError("schema must be paperclip.cad-intake.v1")
    title = require_text(data.get("title"), "title")
    original = require_text(data.get("original_request"), "original_request")
    objective = require_text(data.get("objective"), "objective")
    context_raw = data.get("context", {})
    if not isinstance(context_raw, dict):
        raise IntakeError("context must be an object")
    context = {str(key): require_text(value, f"context.{key}") for key, value in context_raw.items()}
    lists = {key: require_text_list(data, key) for key in LIST_FIELDS}
    criteria = require_records(data, "acceptance_criteria", ("id", "text", "verification"))
    deliverables = require_records(data, "deliverables", ("id", "name", "description"))

    sources_raw = data.get("source_leads", [])
    if not isinstance(sources_raw, list):
        raise IntakeError("source_leads must be an array")
    sources = []
    for index, item in enumerate(sources_raw):
        if not isinstance(item, dict):
            raise IntakeError(f"source_leads[{index}] must be an object")
        sources.append({field: require_text(item.get(field), f"source_leads[{index}].{field}") for field in ("title", "url", "relevance")})

    context_lines = [f"**{key.replace('_', ' ').title()}:** {value}" for key, value in context.items()]
    criteria_lines = [f"**{item['id']}:** {item['text']}  \n  Verification: {item['verification']}" for item in criteria]
    deliverable_lines = [f"**{item['id']} — {item['name']}:** {item['description']}" for item in deliverables]
    source_lines = [f"[{item['title']}]({item['url']}) — {item['relevance']}" for item in sources]

    return f"""# {title}

## Original request

> {original.replace(chr(10), chr(10) + '> ')}

## Objective

{objective}

## Context

{bullets(context_lines)}

## Explicit constraints

{bullets(lists['constraints'])}

## Assumptions requiring confirmation or verification

{bullets(lists['assumptions'])}

## Open questions

{bullets(lists['open_questions'])}

## Required research

{bullets(lists['research_questions'])}

## Authoritative source leads

{bullets(source_lines)}

## Acceptance criteria

{bullets(criteria_lines)}

## Required deliverables

{bullets(deliverable_lines)}

## Authority boundaries

{bullets(lists['authority_boundaries'])}

## CoS orchestration directive

Create the applicable gated child/linked issue graph for requirements, architecture, detailed CAD/assembly, DfAM, deterministic validation, Bambu Studio/X2D preparation, configuration control, formal release review, and independent final audit. Assign all work through the CoS. Require producer/reviewer independence, systematic handoff packets, first-class blockers, and three-cycle escalation. Preserve editable parametric source and validated STEP as authoritative; treat mesh and slicer files as derived.

The Configuration Controller must produce `release-index.json` conforming to `paperclip.cad-release.v1`. The root may reach technical readiness only after all applicable gates pass, artifact hashes/revisions agree, and Critical/Major findings are closed. Technical readiness does not authorize physical printing, publication, procurement, or external release.

## Intake provenance

- Schema: `paperclip.cad-intake.v1`
- Normalized intake SHA-256: `{source_hash}`
"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="path to intake JSON")
    parser.add_argument("--output", default="-", help="output Markdown path or - for stdout")
    args = parser.parse_args()
    try:
        source = Path(args.input).resolve()
        raw = source.read_bytes()
        data = json.loads(raw)
        if not isinstance(data, dict):
            raise IntakeError("input root must be an object")
        markdown = render(data, hashlib.sha256(raw).hexdigest())
        if args.output == "-":
            sys.stdout.write(markdown)
        else:
            output = Path(args.output)
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(markdown, encoding="utf-8")
        return 0
    except (OSError, json.JSONDecodeError, IntakeError) as exc:
        print(json.dumps({"valid": False, "error": str(exc)}, sort_keys=True), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
