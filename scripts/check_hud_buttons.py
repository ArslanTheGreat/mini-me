#!/usr/bin/env python3
"""List every button the client creates, and fail if one is a swing, sprint or board button.

The owner's rule, given twice: no SWING button, no SPRINT button, no BOARD button. A tap anywhere in the
world swings. This checker reads the client source, finds every `Instance.new("TextButton")` and
`Instance.new("ImageButton")`, takes the nearest Name and Text assignment that follows it, prints a table,
and exits 1 when a name or text mentions swing, sprint or board.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client"
BANNED = ("swing", "sprint", "board")

NEW_BUTTON = re.compile(r'Instance\.new\("(TextButton|ImageButton)"\)')
NAME_ASSIGN = re.compile(r'^\s*(\w+)\.Name\s*=\s*"([^"]*)"')
TEXT_ASSIGN = re.compile(r'^\s*(\w+)\.Text\s*=\s*"([^"]*)"')


def buttons_in(path: Path) -> list[dict[str, object]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    found: list[dict[str, object]] = []
    for index, line in enumerate(lines):
        match = NEW_BUTTON.search(line)
        if not match:
            continue
        # the variable the button is assigned to, e.g. `local swingPad = Instance.new("TextButton")`
        var_match = re.search(r"(\w+)\s*=\s*Instance\.new\(", line)
        var = var_match.group(1) if var_match else ""
        name = ""
        text = ""
        # look ahead a short window for this variable's Name and Text
        for ahead in lines[index + 1 : index + 14]:
            name_match = NAME_ASSIGN.match(ahead)
            if name_match and (not var or name_match.group(1) == var) and not name:
                name = name_match.group(2)
            text_match = TEXT_ASSIGN.match(ahead)
            if text_match and (not var or text_match.group(1) == var) and not text:
                text = text_match.group(2)
        found.append({"file": path.name, "line": index + 1, "kind": match.group(1), "var": var, "name": name, "text": text})
    return found


def main() -> int:
    if not CLIENT.is_dir():
        print(f"client folder not found: {CLIENT}")
        return 1
    rows: list[dict[str, object]] = []
    for path in sorted(CLIENT.glob("*.luau")):
        rows.extend(buttons_in(path))

    print(f"{'file:line':34s} {'kind':11s} {'name':22s} text")
    print("-" * 92)
    for row in rows:
        where = f"{row['file']}:{row['line']}"
        print(f"{where:34s} {str(row['kind']):11s} {str(row['name'] or row['var']):22s} {row['text']!r}")
    print("-" * 92)
    print(f"buttons the client creates: {len(rows)}")

    bad = []
    for row in rows:
        blob = f"{row['name']} {row['text']} {row['var']}".lower()
        for word in BANNED:
            if word in blob:
                bad.append((row, word))

    if bad:
        print("\nFAIL: an action button is on screen")
        for row, word in bad:
            print(f"  - {row['file']}:{row['line']} {row['name'] or row['var']} mentions '{word}'")
        return 1
    print("PASS: no swing, sprint or board button is created by the client")
    return 0


if __name__ == "__main__":
    sys.exit(main())
