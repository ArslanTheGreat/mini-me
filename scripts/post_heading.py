#!/usr/bin/env python3
"""Add one heading to the top of BOARD-BUFFY.md, before a push.

    python3 scripts/post_heading.py --from BUFFY --topic "claim holds: the bag is closed" \\
        --line "BagClient builds the bag closed at line 96." \\
        --line "No place version."

It writes `### [YYYY-MM-DD HH:MM] FROM: BUFFY`, a bold topic line, and one or two lines
of what landed - just above the newest heading. It inserts, never replaces: every older heading
stays in place, and the script refuses to run when the file has no dated heading.

While `plans/BOOFY-CLAIM.md` is present the claim is open, and the topic line must name the claim
in its first line (the same rule `scripts/test/test_claim_heading.py` checks on the board).
`--from` changes the name after FROM. `--dry-run` prints the block and writes nothing.
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOARD = ROOT / "BOARD-BUFFY.md"
CLAIM = ROOT / "plans" / "BOOFY-CLAIM.md"
CLAIM_NAMES = ("claim", "plans/boofy-claim.md")
LINE_LIMIT = 2


def claim_is_open() -> bool:
    """The claim is held while its pinned file exists, the same rule the board test uses."""
    return CLAIM.exists()


def first_heading(lines: list[str]) -> int | None:
    """Index of the first dated heading; some boards carry title lines above it."""
    for index, line in enumerate(lines):
        if line.startswith("### ["):
            return index
    return None


def block(who: str, topic: str, lines: list[str], now: datetime | None = None) -> str:
    stamp = (now or datetime.now()).strftime("%Y-%m-%d %H:%M")
    body = "\n".join(lines)
    return "### [%s] FROM: %s\n\n**%s**\n\n%s\n\n" % (stamp, who, topic, body)


def check(who: str, topic: str, lines: list[str], claim_open: bool = False) -> list[str]:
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
    if claim_open and not any(name in topic.lower() for name in CLAIM_NAMES):
        found.append("the open claim in plans/BOOFY-CLAIM.md must be named in --topic "
                     "(start it with \"claim holds: ...\")")
    return found


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Post one heading to BOARD-BUFFY.md.")
    parser.add_argument("--from", dest="who", default="BUFFY", help="the name after FROM")
    parser.add_argument("--topic", required=True, help="one line saying what this push is")
    parser.add_argument("--line", action="append", default=[],
                        help="one line of what landed; give this once or twice")
    parser.add_argument("--dry-run", action="store_true", help="print it, write nothing")
    args = parser.parse_args(argv)

    bad = check(args.who, args.topic, args.line, claim_is_open())
    if bad:
        for line in bad:
            print("post_heading: " + line, file=sys.stderr)
        return 2
    if not BOARD.exists():
        print("post_heading: %s is missing" % BOARD.name, file=sys.stderr)
        return 2

    text = BOARD.read_text(encoding="utf-8")
    lines = text.splitlines(keepends=True)
    at = first_heading(lines)
    if at is None:
        print("post_heading: %s has no dated heading, so this is not the board shape I know. "
              "Nothing written." % BOARD.name, file=sys.stderr)
        return 2

    added = block(args.who, args.topic, args.line)
    if args.dry_run:
        print(added, end="")
        return 0

    before = [line for line in lines if line.startswith("### [")]
    lines[at:at] = [added]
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
