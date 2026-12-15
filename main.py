#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today.

Writes a single hand-written late excuse to /output/entry.txt
(or $OUTPUT_DIR/entry.txt). The line is fixed, one sentence, and
validated against the gate before writing: UTF-8, 1-200 characters,
single line, not only whitespace.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# Chosen from ten candidates for instant clarity, surprise, and a
# specific little scene with the punchline last: no traffic, no
# oversleeping, no broken alarm -- just a toddler, an invisible
# phone, and six obedient minutes on hold.
LINE = (
    "A toddler handed me an invisible phone, whispered "
    "\"it's for you,\" and I stayed on hold for six minutes."
)


def check(line: str) -> list[str]:
    problems = []
    if not line.strip():
        problems.append("empty or only whitespace")
    if not 1 <= len(line) <= 200:
        problems.append(f"length {len(line)} outside 1-200")
    if "\n" in line or "\r" in line:
        problems.append("must be a single line")
    if line != line.strip():
        problems.append("leading or trailing whitespace")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("not valid UTF-8")
    return problems


def main() -> int:
    problems = check(LINE)
    if problems:
        for problem in problems:
            print(f"gate: {problem}", file=sys.stderr)
        return 1
    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    saved = target.read_text(encoding="utf-8")
    if saved != LINE or check(saved):
        print("gate: written entry does not match", file=sys.stderr)
        return 1
    print(f"wrote {target}: {len(saved)} characters, "
          f"{len(saved.encode('utf-8'))} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
