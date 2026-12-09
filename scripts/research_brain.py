#!/usr/bin/env python3
"""Deterministic research ledger for Hidden Gems.

This is not an AI. It reads the research log, the progress feed and the checklist,
scores coverage, and writes a small state file, a report and an append-only history.
Run it after every research or feature pass so the next pass starts from the data.

Usage:
  python3 scripts/research_brain.py           # refresh state, report and history
  python3 scripts/research_brain.py --check   # exit 1 when the state is stale
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT / "research" / "visual-inspiration-log.md"
PROGRESS = ROOT / "projects" / "hidden-gems" / "progress.json"
CHECKLIST = ROOT / "CHECKLIST.md"
BRAIN = ROOT / "brain"
STATE = BRAIN / "state.json"
REPORT = BRAIN / "REPORT.md"
HISTORY = BRAIN / "history.jsonl"

ENTRY = re.compile(r"^### (R-\d+) \| (\w+)\s*$", re.M)
EVIDENCE = re.compile(r"^- Evidence: (\S+)", re.M)
MAPS = re.compile(r"^- Maps to: (.+)$", re.M)
CHECK = re.compile(r"^- \[(x| )\] (.+)$", re.M)


def parse_research(text: str) -> list[dict]:
    entries = []
    matches = list(ENTRY.finditer(text))
    for index, match in enumerate(matches):
        block = text[match.end() : matches[index + 1].start() if index + 1 < len(matches) else len(text)]
        evidence = EVIDENCE.search(block)
        maps = MAPS.search(block)
        entries.append(
            {
                "id": match.group(1),
                "type": match.group(2),
                "evidence": evidence.group(1) if evidence else "unknown",
                "maps": maps.group(1).strip() if maps else "",
            }
        )
    return entries


def parse_checklist(text: str) -> tuple[list[str], list[str]]:
    done, open_items = [], []
    current: tuple[str, list[str]] | None = None
    for line in text.splitlines():
        match = CHECK.match(line)
        if match:
            if current:
                (done if current[0] == "x" else open_items).append(" ".join(current[1]).strip())
            current = (match.group(1), [match.group(2).strip()])
        elif current and line.startswith("  ") and line.strip():
            current[1].append(line.strip())
        elif current:
            (done if current[0] == "x" else open_items).append(" ".join(current[1]).strip())
            current = None
    if current:
        (done if current[0] == "x" else open_items).append(" ".join(current[1]).strip())
    return done, open_items


def build_state() -> dict:
    research_text = RESEARCH.read_text()
    checklist_text = CHECKLIST.read_text()
    progress = json.loads(PROGRESS.read_text())
    research = parse_research(research_text)
    done, open_items = parse_checklist(checklist_text)
    viewed = [entry for entry in research if entry["evidence"] == "viewed"]
    by_type: dict[str, int] = {}
    for entry in research:
        by_type[entry["type"]] = by_type.get(entry["type"], 0) + 1
    slices = {f"S{index}": 0 for index in range(1, 10)}
    for entry in research:
        for slice_id in slices:
            if slice_id in entry["maps"]:
                slices[slice_id] += 1
    uncovered = [slice_id for slice_id, count in slices.items() if count == 0]
    next_steps = open_items[:5] + [f"Research {slice_id}" for slice_id in uncovered[:3]]
    digest = hashlib.sha256(
        (research_text + checklist_text + json.dumps(progress, sort_keys=True)).encode()
    ).hexdigest()
    return {
        "generated": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "hash": digest,
        "research": {
            "total": len(research),
            "viewed": len(viewed),
            "by_type": by_type,
            "slices": slices,
            "uncovered": uncovered,
        },
        "features": len(progress.get("features", [])),
        "checklist": {"done": len(done), "open": len(open_items), "open_items": open_items},
        "next": next_steps,
    }


def render(state: dict) -> str:
    lines = [
        "# Hidden Gems Brain",
        "",
        f"Generated: {state['generated']}",
        "",
        "## Research",
        "",
        f"- Sources: {state['research']['total']} ({state['research']['viewed']} viewed)",
        f"- By type: {state['research']['by_type']}",
        f"- By slice: {state['research']['slices']}",
        f"- Uncovered: {state['research']['uncovered'] or 'none'}",
        "",
        "## Build",
        "",
        f"- Features: {state['features']}",
        f"- Checklist: {state['checklist']['done']} done, {state['checklist']['open']} open",
        "",
        "## Next",
        "",
    ]
    lines.extend(f"- {item}" for item in state["next"])
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    state = build_state()
    if args.check:
        old = json.loads(STATE.read_text()) if STATE.exists() else {}
        if old.get("hash") != state["hash"]:
            print("brain: stale; run python3 scripts/research_brain.py")
            return 1
        print("brain: current")
        return 0
    BRAIN.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(state, indent=2) + "\n")
    REPORT.write_text(render(state))
    with HISTORY.open("a") as handle:
        handle.write(
            json.dumps(
                {
                    "generated": state["generated"],
                    "hash": state["hash"],
                    "research": state["research"]["total"],
                    "viewed": state["research"]["viewed"],
                    "features": state["features"],
                    "open": state["checklist"]["open"],
                }
            )
            + "\n"
        )
    print(
        f"brain: {state['research']['total']} sources, {state['features']} features, "
        f"{state['checklist']['open']} open items"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
