#!/usr/bin/env python3
"""Add one heading to the top of BOARD-BUFFY.md, before a push.

    python3 scripts/post_heading.py --topic "the bag is closed" \\
        --line "BagClient builds the bag closed at line 96." \\
        --line "Pushed 1234abc. No place version."

It writes `### [YYYY-MM-DD HH:MM] FROM: PARTNER`, a bold topic line, and one or two lines
of what landed - just under the header. It inserts, never replaces: every older heading
stays in place, and the script refuses to run when the file does not look like the board.

`--from` changes the name after FROM. `--dry-run` prints the block and writes nothing.
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOARD = ROOT / "BOARD-BUFFY.md"
LINE_LIMIT = 2
INSERT_AT = 5  # under the title and the two how-to lines


def block(who: str, topic: str, lines: list[str], now: datetime | None = None) -> str:
    stamp = (now or datetime.now()).strftime("%Y-%m-%d %H:%M")
    body = "\n".join(lines)
    return "### [%s] FROM: %s\n\n**%s**\n\n%s\n\n" % (stamp, who, topic, body)


def check(who: str, topic: str, lines: list[str]) -> list[str]:
    """Everything that would make the heading read wrong, as one line each."""
    found = []
    for name, value in (("--from", who), ("--topic", topic)):
        if not value.strip():
            found.append("%s is empty" % name)
        elif "\n" in value or value.lstrip().startswith("#"):
            found.append("%s must be one plain line, not a heading" % name)
    if not lines:
        found.append("give one --line: what landed")
    if len(lines) > LINE_LIMIT:
        found.append("%d --line values, but the board takes %d" % (len(lines), LINE_LIMIT))
    for value in lines:
        if not value.strip():
            found.append("an empty --line says nothing")
        elif "\n" in value or value.lstrip().startswith("#"):
            found.append("a --line must be one plain line, not a heading: %r" % value[:40])
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description="Post one heading to BOARD-BUFFY.md.")
    parser.add_argument("--from", dest="who", default="PARTNER", help="the name after FROM")
    parser.add_argument("--topic", required=True, help="one line saying what this push is")
    parser.add_argument("--line", action="append", default=[],
                        help="one line of what landed; give this once or twice")
    parser.add_argument("--dry-run", action="store_true", help="print it, write nothing")
    args = parser.parse_args()

    bad = check(args.who, args.topic, args.line)
    if bad:
        for line in bad:
            print("post_heading: " + line, file=sys.stderr)
        return 2
    if not BOARD.exists():
        print("post_heading: %s is missing" % BOARD.name, file=sys.stderr)
        return 2

    text = BOARD.read_text(encoding="utf-8")
    lines = text.splitlines(keepends=True)
    if len(lines) <= INSERT_AT or not lines[INSERT_AT].startswith("### ["):
        print("post_heading: %s does not start with a heading at line %d, so this is not the "
              "board shape I know. Nothing written." % (BOARD.name, INSERT_AT + 1),
              file=sys.stderr)
        return 2

    added = block(args.who, args.topic, args.line)
    if args.dry_run:
        print(added, end="")
        return 0

    before = [line for line in lines if line.startswith("### [")]
    lines[INSERT_AT:INSERT_AT] = [added]
    BOARD.write_text("".join(lines), encoding="utf-8")

    after = [line for line in BOARD.read_text(encoding="utf-8").splitlines(keepends=True)
             if line.startswith("### [")]
    lost = [line for line in before if line not in after]
    print("posted: %s" % added.splitlines()[0])
    print("headings: %d before, %d after, %d older headings lost" % (len(before), len(after),
                                                                     len(lost)))
    return 1 if lost or len(after) != len(before) + 1 else 0


if __name__ == "__main__":
    sys.exit(main())
