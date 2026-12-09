#!/usr/bin/env python3
"""Fail-closed gate for research/visual-inspiration-log.md.

Run from the mini-me repo root:

    python3 scripts/check_research.py                  # default log path, defaults below
    python3 scripts/check_research.py --min-total 15 --min-youtube 4
    python3 scripts/check_research.py --slice S1       # per-slice minimums

Entry format the log must use (one block per source):

    ### R-001 | youtube
    - URL: https://www.youtube.com/watch?v=XXXXXXXXXXX
    - Evidence: viewed | metadata-only
    - Seen: 02:14 - what is on screen at that timestamp (>= 40 chars)
    - Takeaway: the design decision this changes in hidden-gems (>= 30 chars)
    - Maps to: S1 pickaxe (slice id + file or spec it feeds)

Types: youtube | image | roblox | github. An `image` entry may use
`- File: projects/hidden-gems/art/refs/<name>.png` instead of a URL; the file must exist.
`Evidence: metadata-only` entries are allowed but never count toward the per-type
minimums, so a model that cannot actually watch a video cannot fake the gate.

Exit 0 = gate open, 1 = gate closed (reasons printed), 2 = usage error.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

HEADER = re.compile(r"^###\s+(R-\d+)\s*\|\s*(youtube|image|roblox|github)\s*$", re.I)
FIELD = re.compile(r"^-\s*([A-Za-z ]+):\s*(.*)$")
TIMESTAMP = re.compile(r"\b\d{1,2}:\d{2}(?::\d{2})?\b")
BAD_HOSTS = ("example.com", "example.org", "localhost", "xxxxxxxx", "...")


def parse(text: str) -> list[dict]:
    entries: list[dict] = []
    cur: dict | None = None
    for line in text.splitlines():
        m = HEADER.match(line.strip())
        if m:
            cur = {"id": m.group(1), "type": m.group(2).lower(), "fields": {}}
            entries.append(cur)
            continue
        if cur is not None:
            f = FIELD.match(line.strip())
            if f:
                cur["fields"][f.group(1).strip().lower()] = f.group(2).strip()
    return entries


def validate(entry: dict, root: Path) -> tuple[list[str], bool]:
    """Return (problems, counts_toward_minimums)."""
    p: list[str] = []
    f = entry["fields"]
    kind = entry["type"]
    url = f.get("url", "")
    file_ = f.get("file", "")
    evidence = f.get("evidence", "").lower()
    seen = f.get("seen", "")
    take = f.get("takeaway", "")
    if kind == "image" and file_:
        if not (root / file_).is_file():
            p.append(f"File does not exist: {file_}")
    else:
        if not url.startswith(("http://", "https://")):
            p.append("URL missing or not http(s)")
        elif any(b in url.lower() for b in BAD_HOSTS):
            p.append(f"URL looks like a placeholder: {url}")
    if evidence not in ("viewed", "metadata-only"):
        p.append("Evidence must be 'viewed' or 'metadata-only'")
    if len(seen) < 40:
        p.append("Seen: needs >= 40 chars describing what was actually observed")
    if kind == "youtube" and not TIMESTAMP.search(seen):
        p.append("youtube entry needs a mm:ss timestamp in Seen:")
    if len(take) < 30:
        p.append("Takeaway: needs >= 30 chars (a concrete design decision)")
    if not f.get("maps to"):
        p.append("Maps to: missing")
    blob = " ".join(f.values()).upper()
    if "TODO" in blob or "TBD" in blob:
        p.append("contains TODO/TBD")
    counts = not p and evidence == "viewed"
    return p, counts


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--log", default="research/visual-inspiration-log.md")
    ap.add_argument("--design", default="toolbox/roblox-game-design.md")
    ap.add_argument("--min-total", type=int, default=15)
    ap.add_argument("--min-youtube", type=int, default=3)
    ap.add_argument("--min-image", type=int, default=5)
    ap.add_argument("--min-roblox", type=int, default=2)
    ap.add_argument("--min-github", type=int, default=3)
    ap.add_argument("--root", default=".")
    ap.add_argument(
        "--slice",
        default="",
        help="e.g. S1. Only count entries whose 'Maps to' starts with this id, "
        "and use per-slice minimums (3 images, 4 total) unless overridden.",
    )
    a = ap.parse_args()

    if a.slice:
        defaults = {"min_total": 15, "min_youtube": 3, "min_image": 5, "min_roblox": 2, "min_github": 3}
        slice_defaults = {"min_total": 4, "min_youtube": 0, "min_image": 3, "min_roblox": 0, "min_github": 0}
        for k, v in slice_defaults.items():
            if getattr(a, k) == defaults[k]:
                setattr(a, k, v)

    root = Path(a.root).resolve()
    log = root / a.log
    if not log.is_file():
        print(f"GATE CLOSED: {a.log} does not exist")
        return 1
    entries = parse(log.read_text(encoding="utf-8"))
    if a.slice:
        want = a.slice.strip().upper()
        entries = [e for e in entries if e["fields"].get("maps to", "").strip().upper().startswith(want)]

    problems: list[str] = []
    counted = {"youtube": 0, "image": 0, "roblox": 0, "github": 0}
    seen_keys: set[str] = set()
    for e in entries:
        errs, ok = validate(e, root)
        key = (e["fields"].get("url") or e["fields"].get("file") or "").strip().lower()
        if key and key in seen_keys:
            errs.append("duplicate source")
        seen_keys.add(key)
        for msg in errs:
            problems.append(f"{e['id']} ({e['type']}): {msg}")
        if ok and not errs:
            counted[e["type"]] += 1

    total = sum(counted.values())
    needs = {
        "youtube": a.min_youtube,
        "image": a.min_image,
        "roblox": a.min_roblox,
        "github": a.min_github,
    }
    for kind, minimum in needs.items():
        if counted[kind] < minimum:
            problems.append(f"need >= {minimum} valid 'viewed' {kind} entries, have {counted[kind]}")
    if total < a.min_total:
        problems.append(f"need >= {a.min_total} valid 'viewed' entries total, have {total}")

    design = root / a.design
    if not design.is_file():
        problems.append(f"{a.design} does not exist")
    else:
        d = design.read_text(encoding="utf-8")
        if "seed stub" in d.lower() or re.search(r"\bTODO\b", d):
            problems.append(f"{a.design} still contains 'seed stub' or TODO markers")

    print(f"entries parsed: {len(entries)} valid+viewed: {total} by type: {counted}")
    if problems:
        print("GATE CLOSED:")
        for msg in problems:
            print(f" - {msg}")
        return 1
    print("GATE OPEN")
    return 0


if __name__ == "__main__":
    sys.exit(main())
