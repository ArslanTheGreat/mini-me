#!/usr/bin/env python3
"""Check the save lock, and take it so two saves cannot hold it at once.

    python3 scripts/lock_check.py
    python3 scripts/lock_check.py take --holder PARTNER

Reads `SAVE-LOCK.md` and prints one verdict:

    LOCK FREE     nobody holds it, or the holder is past EXPIRES - the rule says that is free
    LOCK HELD     a name inside its 20 minutes, with the time it ends
    LOCK STALE    a name past EXPIRES - exit 1, so a stale lock is a fault and not a queue

The lock is free past its expiry, so a stale lock never blocks a save; it still has to be said on
the board, and this check is what says it. A file it cannot read exits 2.

`take` writes your name, the time and an expiry 20 minutes ahead, and keeps every other line in the
file. It is refused while another name holds the lock, and refused for the second take by the same
name: one save holder at a time, and no double take. A stale lock is taken over with a line that
says so.
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCK = ROOT / "SAVE-LOCK.md"
FIELDS = ("HOLDER", "SINCE", "EXPIRES")
CLAIM_MINUTES = 20


def parse_lock(text: str, name: str = LOCK.name) -> dict[str, str]:
    """The three fields in the lock, or a ValueError saying what is missing."""
    found: dict[str, str] = {}
    for line in text.splitlines():
        head, _, tail = line.partition(":")
        if head.strip().upper() in FIELDS:
            found[head.strip().upper()] = tail.strip()
    missing = [field for field in FIELDS if not found.get(field)]
    if missing:
        raise ValueError("%s has no %s" % (name, " or ".join(missing)))
    return found


def read_lock(path: Path) -> dict[str, str]:
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as error:
        raise ValueError("cannot read %s: %s" % (path, error)) from error
    return parse_lock(text, str(path))


def stamp(text: str, holder: str, since: datetime, expires: datetime) -> str:
    """The same lock text with only the three fields written, every other line kept."""
    values = {
        "HOLDER": holder,
        "SINCE": since.strftime("%Y-%m-%d %H:%M") + " local",
        "EXPIRES": expires.strftime("%Y-%m-%d %H:%M") + " local",
    }
    out: list[str] = []
    for line in text.splitlines():
        head, sep, _ = line.partition(":")
        field = head.strip().upper()
        if sep and field in values:
            out.append("%s: %s" % (field, values[field]))
        else:
            out.append(line)
    return "\n".join(out) + ("\n" if text.endswith("\n") else "")


def take(path: Path, holder: str, now: datetime) -> tuple[int, str]:
    """Take the lock for one name, or refuse. One holder at a time, and no double take."""
    holder = holder.strip()
    if not holder or holder.lower() == "nobody":
        return 2, "lock_check: take needs a real holder name, not %r" % holder
    try:
        text = path.read_text(encoding="utf-8")
        found = parse_lock(text, str(path))
        word, reason = state(found, now)
    except (OSError, ValueError) as error:
        return 2, "lock_check: %s" % error
    if word == "HELD":
        if found["HOLDER"].strip().lower() == holder.lower():
            return 1, "LOCK REFUSED - %s already holds it: %s" % (holder, reason)
        return 1, "LOCK REFUSED - another name holds it: %s" % reason
    expires = now + timedelta(minutes=CLAIM_MINUTES)
    try:
        path.write_text(stamp(text, holder, now, expires), encoding="utf-8")
    except OSError as error:
        return 2, "lock_check: cannot write %s: %s" % (path, error)
    took_over = " took over the stale lock from %s" % found["HOLDER"] if word == "STALE" else ""
    return 0, "LOCK TAKEN - held by %s until %s%s" % (
        holder, expires.strftime("%Y-%m-%d %H:%M"), took_over)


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
    parser = argparse.ArgumentParser(description="Check who holds the save lock, or take it.")
    parser.add_argument("command", nargs="?", choices=("check", "take"), default="check",
                        help="check the lock (default), or take it")
    parser.add_argument("--lock", default=str(LOCK), help="the lock file to read")
    parser.add_argument("--holder", default=None, help="your name, for take")
    args = parser.parse_args()
    now = datetime.now().replace(second=0, microsecond=0)

    if args.command == "take":
        if not args.holder:
            print("lock_check: take needs --holder", file=sys.stderr)
            return 2
        code, line = take(Path(args.lock), args.holder, now)
        print(line, file=sys.stdout if code != 2 else sys.stderr)
        return code

    try:
        found = read_lock(Path(args.lock))
        word, reason = state(found, now)
    except ValueError as error:
        print("lock_check: %s" % error, file=sys.stderr)
        return 2

    print("LOCK %s - %s" % (word, reason))
    return 1 if word == "STALE" else 0


if __name__ == "__main__":
    sys.exit(main())
