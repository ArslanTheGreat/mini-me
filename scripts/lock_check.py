#!/usr/bin/env python3
"""Check the save lock, so a forgotten name cannot block both sides.

    python3 scripts/lock_check.py

Reads `SAVE-LOCK.md` and prints one verdict:

    LOCK FREE     nobody holds it, or the holder is past EXPIRES - the rule says that is free
    LOCK HELD     a name inside its 20 minutes, with the time it ends
    LOCK STALE    a name past EXPIRES - exit 1, so a stale lock is a fault and not a queue

The lock is free past its expiry, so a stale lock never blocks a save; it still has to be said on
the board, and this check is what says it. A file it cannot read exits 2.
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCK = ROOT / "SAVE-LOCK.md"
FIELDS = ("HOLDER", "SINCE", "EXPIRES")


def read_lock(path: Path) -> dict[str, str]:
    """The three fields in the lock, or a ValueError saying what is missing."""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as error:
        raise ValueError("cannot read %s: %s" % (path, error)) from error
    found: dict[str, str] = {}
    for line in text.splitlines():
        head, _, tail = line.partition(":")
        if head.strip().upper() in FIELDS:
            found[head.strip().upper()] = tail.strip()
    missing = [name for name in FIELDS if not found.get(name)]
    if missing:
        raise ValueError("%s has no %s" % (path, " or ".join(missing)))
    return found


def state(found: dict[str, str], now: datetime) -> tuple[str, str]:
    """One word and one reason, from the holder and the expiry."""
    holder = found["HOLDER"]
    # A released lock writes no times, so `nobody` is read before the times are parsed: the normal
    # end state of every save must not fail the check.
    if holder.lower() == "nobody":
        return "FREE", "nobody holds it"
    try:
        expires = datetime.strptime(found["EXPIRES"].replace(" local", ""), "%Y-%m-%d %H:%M")
        since = datetime.strptime(found["SINCE"].replace(" local", ""), "%Y-%m-%d %H:%M")
    except ValueError:
        raise ValueError("%s: SINCE or EXPIRES is not a YYYY-MM-DD HH:MM time" % LOCK.name) from None
    if now >= expires:
        return "STALE", ("held by %s since %s, expired at %s - free under the rule, say on your "
                         "board that you took it over" % (
                             holder, since.strftime("%Y-%m-%d %H:%M"),
                             expires.strftime("%Y-%m-%d %H:%M")))
    return "HELD", "held by %s until %s" % (holder, expires.strftime("%Y-%m-%d %H:%M"))


def main() -> int:
    parser = argparse.ArgumentParser(description="Check who holds the save lock.")
    parser.add_argument("--lock", default=str(LOCK), help="the lock file to read")
    args = parser.parse_args()

    try:
        found = read_lock(Path(args.lock))
        word, reason = state(found, datetime.now().replace(second=0, microsecond=0))
    except ValueError as error:
        print("lock_check: %s" % error, file=sys.stderr)
        return 2

    print("LOCK %s - %s" % (word, reason))
    return 1 if word == "STALE" else 0


if __name__ == "__main__":
    sys.exit(main())
