#!/usr/bin/env python3
"""Check the queue files, so no side can sit with an empty NOW and work in NEXT.

    python3 scripts/queue_check.py

Four queues must exist: `plans/QUEUE-BUILD.md`, `plans/QUEUE-STUDIO.md`, `plans/QUEUE-REPO.md`
and `plans/QUEUE-BOOFY.md`. Each one must hold `## DONE`, `## NOW` and `## NEXT`, must link to
`docs/STANDING-RULES.md`, and must not have an empty NOW while its NEXT list has an item. That is
the owner's no-downtime rule made mechanical: a queue with work waiting and nothing running is a
fault, not a break.

Exit 0 with `QUEUE OK`, or exit 1 with one line per fault.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QUEUES = ("QUEUE-BUILD.md", "QUEUE-STUDIO.md", "QUEUE-REPO.md", "QUEUE-BOOFY.md")
LISTS = ("DONE", "NOW", "NEXT")
RULES = "docs/STANDING-RULES.md"
ITEM = re.compile(r"^\s*\d+\.\s+\S")
MOST_NEXT = 5


def sections(text: str) -> dict[str, list[str]]:
    """The body of each `## NAME` section, keyed by the name in capitals."""
    found: dict[str, list[str]] = {}
    name = None
    for line in text.splitlines():
        if line.startswith("## "):
            name = line[3:].strip().upper()
            found.setdefault(name, [])
            continue
        if name is not None:
            found[name].append(line)
    return found


def body(lines: list[str]) -> str:
    return "\n".join(line for line in lines if line.strip()).strip()


def next_items(lines: list[str]) -> int:
    return sum(1 for line in lines if ITEM.match(line))


def faults_file(path: Path) -> list[str]:
    name = path.name
    if not path.is_file():
        return ["%s: missing - no queue for this side" % name]
    text = path.read_text(encoding="utf-8")
    found = sections(text)
    faults = []
    for wanted in LISTS:
        if wanted not in found:
            faults.append("%s: no ## %s list" % (name, wanted))
    if RULES not in text:
        faults.append("%s: does not link %s" % (name, RULES))
    if "NEXT" in found:
        items = next_items(found["NEXT"])
        if items > MOST_NEXT:
            faults.append("%s: NEXT holds %d items, over the five the owner set"
                          % (name, items))
        if items and "NOW" in found and not body(found["NOW"]):
            faults.append("%s: NOW is empty while NEXT holds %d items - rule never-idle"
                          % (name, items))
    return faults


def faults(plans: Path) -> list[str]:
    found: list[str] = []
    for name in QUEUES:
        found.extend(faults_file(plans / name))
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--plans", default=str(ROOT / "plans"),
                        help="the folder the queue files live in")
    args = parser.parse_args()

    plans = Path(args.plans)
    found = faults(plans)
    for fault in found:
        print(fault)
    if found:
        print("queue faults: %d" % len(found))
        return 1
    print("queues: %d, all with DONE, NOW and NEXT, none idle" % len(QUEUES))
    print("QUEUE OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
