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

# Pass 111: every tool must have ONE input path and no visible button. Each entry is the tool id, the file it
# is bound in, and the binding name. A missing tool id or a button for it is a failure.
TOOL_BINDINGS = {
    "pickaxe": ("MineLifeClient.luau", "HG_Swing"),
    "sack": ("ToolInput.luau", "HG_Use"),
    "lantern": ("ToolInput.luau", "HG_Use"),
    "spyglass": ("ToolInput.luau", "HG_Use"),
    "shield": ("ToolInput.luau", "HG_Use"),
    "bandage": ("ToolInput.luau", "HG_Use"),
}

BIND_ACTION = re.compile(r'BindAction\(\s*"([^"]+)"\s*,\s*[^,]+,\s*(true|false)')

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


def tool_binding_rows() -> tuple[list[str], list[str]]:
    """Check every tool id has one binding, in the expected file, with no visible touch button."""
    problems: list[str] = []
    rows: list[str] = []
    for tool_id, (filename, binding) in sorted(TOOL_BINDINGS.items()):
        path = CLIENT / filename
        if not path.is_file():
            problems.append(f"{tool_id}: {filename} is missing")
            rows.append(f"{tool_id:9s} {filename:22s} {binding:10s} MISSING FILE")
            continue
        text = path.read_text(encoding="utf-8")
        found = [m.group(1) for m in BIND_ACTION.finditer(text)]
        if binding not in found:
            problems.append(f"{tool_id}: {binding} is not bound in {filename} (found {found})")
        # a touch button for a tool would be BindAction(..., true, ...) with that binding name
        makes_button = any(m.group(1) == binding and m.group(2) == "true" for m in BIND_ACTION.finditer(text))
        if makes_button:
            problems.append(
                f"{tool_id}: {binding} in {filename} creates a touch button "
                f"(set the third BindAction argument to false)"
            )
        rows.append(f"{tool_id:9s} {filename:22s} {binding:10s} button: {'YES' if makes_button else 'no'}")
    return rows, problems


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

    # Pass 111: one input path per tool, no button for any of them
    tool_rows, tool_problems = tool_binding_rows()
    print("\ntool        file                   binding    visible button")
    print("-" * 66)
    for line in tool_rows:
        print(line)
    print("-" * 66)
    if tool_problems:
        print("FAIL: a tool has no single input path, or has a button")
        for line in tool_problems:
            print(f"  - {line}")
        return 1
    print(f"PASS: {len(TOOL_BINDINGS)} tools, each with one binding and no button")
    return 0


if __name__ == "__main__":
    sys.exit(main())
