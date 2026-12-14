#!/usr/bin/env python3
"""Write the day page's place versions from the SAVE ACK log, and refuse a stale page.

`docs/day/<date>.md` is the one link to what is true today. The place rows on it are the part
that goes stale in silence: the page said BETA v410 while the place was saved at v439.

    python3 scripts/day_page.py --write   # set each place row to the newest SAVE ACK
    python3 scripts/day_page.py --check   # exit 1 when a row is older or newer than the log

The log is `docs/SAVE-ACKS.md`. The page may be older than the newest ACK only if the ACK is
newer than the page - that is the fault this guard exists for. A page that names a version no ACK
records is a fault too, so a guess cannot look like a save.

`--write` changes only the version and "saved in" cells of a place row. The prose, the order and
the red list stay hand-written. `--page PATH` reads another page, for the tests.
"""
from __future__ import annotations

import argparse
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ACKS = ROOT / "docs" / "SAVE-ACKS.md"
DAY = ROOT / "docs" / "day"
VERSION = re.compile(r"\*\*v(\d+)\*\*")
ACK_VERSION = re.compile(r"\*\*v(\d+)\*\*|v(\d+)")


def cells(line: str) -> list[str]:
    """The cells of one Markdown table row, or an empty list when the line is not a row."""
    if not line.lstrip().startswith("|"):
        return []
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def header(cells_: list[str]) -> bool:
    return bool(cells_) and cells_[0].lower() in ("date", "place") and "---" in cells_[1]


def acks(text: str) -> dict[str, tuple[int, str, str, str]]:
    """Newest ACK per place: place -> (version, date, commit, gate)."""
    out: dict[str, tuple[int, str, str, str]] = {}
    for line in text.splitlines():
        row = cells(line)
        if len(row) < 5 or header(row):
            continue
        found = ACK_VERSION.fullmatch(row[2])
        if not found:
            continue
        place = row[1]
        version = int(found.group(1) or found.group(2))
        if place not in out or version > out[place][0]:
            out[place] = (version, row[0], row[3].strip("`"), row[4])
    return out


def page_versions(text: str) -> dict[str, tuple[int, str]]:
    """The version on each place row of a day page: place -> (version, the whole line)."""
    out: dict[str, tuple[int, str]] = {}
    for line in text.splitlines():
        row = cells(line)
        if len(row) < 2:
            continue
        found = VERSION.fullmatch(row[1])
        if found:
            out[row[0]] = (int(found.group(1)), line)
    return out


def saved_in(dated: str, commit: str, gate: str) -> str:
    """The 'saved in' cell: the date and the gate, with the commit when one is recorded."""
    if commit and commit != "-":
        return "%s at `%s`, %s" % (dated, commit, gate)
    return "%s, %s" % (dated, gate)


def faults(page_text: str, ack_text: str) -> list[str]:
    """One line per place whose row is older or newer than its newest SAVE ACK."""
    newest, page = acks(ack_text), page_versions(page_text)
    found: list[str] = []
    for place in sorted(newest):
        version = newest[place][0]
        row = page.get(place)
        if row is None:
            found.append("day page has no row for %s; the newest SAVE ACK is v%d" % (place, version))
        elif row[0] < version:
            found.append("day page is stale: %s says v%d, the newest SAVE ACK is v%d (docs/SAVE-ACKS.md)"
                         % (place, row[0], version))
        elif row[0] > version:
            found.append("day page is ahead: %s says v%d, no SAVE ACK records it (docs/SAVE-ACKS.md)"
                         % (place, row[0]))
    return found


def rewrite(page_text: str, ack_text: str) -> str:
    """The page with every place row set to its newest ACK, and every other line untouched."""
    newest = acks(ack_text)
    out: list[str] = []
    for line in page_text.splitlines():
        row = cells(line)
        if len(row) >= 4 and row[0] in newest and VERSION.fullmatch(row[1]):
            version, dated, commit, gate = newest[row[0]]
            row[1] = "**v%d**" % version
            row[2] = saved_in(dated, commit, gate)
            line = "| " + " | ".join(row) + " |"
        out.append(line)
    return "\n".join(out) + ("\n" if page_text.endswith("\n") else "")


def default_page() -> Path:
    return DAY / ("%s.md" % date.today().isoformat())


def shown(path: Path) -> str:
    """The path relative to the working tree when it is under it, otherwise the path as given.

    `--page` takes a relative path, and `Path("docs/day/x.md").relative_to(ROOT)` raises for it.
    """
    try:
        return str(path.resolve().relative_to(ROOT))
    except ValueError:
        return str(path)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Write or check the day page's place versions.")
    parser.add_argument("--write", action="store_true", help="set the place rows from the SAVE ACK log")
    parser.add_argument("--check", action="store_true", help="exit 1 when a place row is stale")
    parser.add_argument("--page", default=None, help="the page to read (default: today's)")
    args = parser.parse_args(argv)
    page_path = Path(args.page) if args.page else default_page()
    if not page_path.exists():
        print("day_page: no page at %s" % page_path, file=sys.stderr)
        return 2
    page_text = page_path.read_text(encoding="utf-8")
    ack_text = ACKS.read_text(encoding="utf-8")

    if args.write:
        fixed = rewrite(page_text, ack_text)
        if fixed != page_text:
            page_path.write_text(fixed, encoding="utf-8")
            print("day_page: wrote %s from %s" % (shown(page_path), shown(ACKS)))
        else:
            print("day_page: %s already names the newest SAVE ACK" % shown(page_path))

    found = faults(page_path.read_text(encoding="utf-8"), ack_text)
    for line in found:
        print("day-page: " + line, file=sys.stderr)
    if found:
        return 1
    print("DAY PAGE OK - every place row matches its newest SAVE ACK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
