#!/usr/bin/env python3
"""Validate that a JSON input file contains required top-level fields.

Usage:
    python scripts/validate_inputs.py input.json required_inputs.txt

`required_inputs.txt` should contain one required field name per line.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path


def load_required_fields(path: Path) -> list[str]:
    return [line.strip() for line in path.read_text().splitlines() if line.strip() and not line.startswith("#")]


def main() -> int:
    if len(sys.argv) != 3:
        print("Usage: validate_inputs.py <input.json> <required_inputs.txt>", file=sys.stderr)
        return 2

    input_path = Path(sys.argv[1])
    required_path = Path(sys.argv[2])

    try:
        payload = json.loads(input_path.read_text())
    except Exception as exc:  # noqa: BLE001
        print(f"ERROR: could not parse JSON: {exc}", file=sys.stderr)
        return 1

    if not isinstance(payload, dict):
        print("ERROR: input JSON must be an object", file=sys.stderr)
        return 1

    required = load_required_fields(required_path)
    missing = [field for field in required if field not in payload or payload[field] in (None, "", [])]

    if missing:
        print("missing_fields:")
        for field in missing:
            print(f"- {field}")
        return 1

    print("ok: all required fields present")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
