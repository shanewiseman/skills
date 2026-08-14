#!/usr/bin/env python3
"""Parse common test-log signals for release readiness evidence.

Usage:
    python scripts/parse_test_output.py path/to/test.log
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

FAIL_PATTERNS = [
    r"\bFAILED\b",
    r"\bFAILURES?\b",
    r"\bERROR\b",
    r"\bAssertionError\b",
    r"\bTraceback \(most recent call last\):",
]

PASS_PATTERNS = [
    r"\bPASSED\b",
    r"\bpassing\b",
    r"\btests? passed\b",
]

SKIP_PATTERNS = [
    r"\bSKIPPED\b",
    r"\bskipped\b",
    r"\bxfailed\b",
]


def count_patterns(text: str, patterns: list[str]) -> int:
    return sum(len(re.findall(pattern, text, flags=re.IGNORECASE)) for pattern in patterns)


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: parse_test_output.py <test-log-file>", file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    if not path.exists():
        print(f"ERROR: file not found: {path}", file=sys.stderr)
        return 1

    text = path.read_text(errors="replace")
    fail_count = count_patterns(text, FAIL_PATTERNS)
    pass_count = count_patterns(text, PASS_PATTERNS)
    skip_count = count_patterns(text, SKIP_PATTERNS)

    print(f"pass_signals: {pass_count}")
    print(f"failure_signals: {fail_count}")
    print(f"skip_signals: {skip_count}")
    print(f"has_failure_signal: {str(fail_count > 0).lower()}")

    return 0 if fail_count == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
