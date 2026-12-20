#!/usr/bin/env python3
"""Keep docs/SUITE-HEALTH.md in step with the real default test run.

Default: runs `python3 -m unittest discover -s scripts/test`, rebuilds the
failure table and lane counts from that output, and fails if the page differs.
`--log PATH` checks an already saved full-suite log instead (fast, for tests).

TEST ONLY, docs and evidence checker; changes no game value.
"""
from __future__ import annotations

import argparse
import collections
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOC = ROOT / "docs" / "SUITE-HEALTH.md"
CAP = ROOT / "captures" / "map-audit-pass70"
ORIGIN_COMMIT = "5ce298add"
PRE_NPC66_COMMIT = "9632a7172"
NPC66_COMMIT = "bc279ee0f"
LANE_ORDER = ["card", "pickaxe", "map", "NPC", "world", "movement", "suite"]
NP66_MODULES = {
    "test_map_pass4_round15",
    "test_map_pass4_round17",
    "test_map_pass5_round19",
    "test_map_pass7_round13",
    "test_map_pass7_round14",
    "test_map_pass8_round20",
    "test_map_pass8_round4",
    "test_map_pass9_round12",
    "test_map_pass20_round11",
    "test_map_pass3_round14",
}
SPECIAL_LANES = {
    "test_all_luau_parse": "movement",
    "test_one_play_driver": "movement",
    "test_hud_icons": "card",
    "test_play_fault_fixes": "card",
    "test_save_safety": "suite",
    "test_ui_contract": "suite",
    "test_parked_items": "suite",
    "test_r6_audit_round18": "NPC",
    "test_r6_audit_round3": "pickaxe",
    "test_r6_swing_c0": "pickaxe",
    "test_round17_audit": "pickaxe",
    "test_no_action_buttons": "pickaxe",
    "test_deep_gates": "world",
    "test_first_minute_guide": "world",
    "test_first_two_minutes_audit": "world",
    "test_hud_and_zones": "world",
    "test_live_mining_wiring": "world",
    "test_module_contract": "world",
    "test_round3_close_audit": "world",
    "test_radiant_dawn_hold": "map",
    "test_place_contract": "world",
}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def short(text: str, limit: int = 140) -> str:
    text = re.sub(r"/tmp/[A-Za-z0-9_.-]+", "/tmp/<tmp>", text)
    text = " ".join(text.split()).replace("|", "/")
    if len(text) > limit:
        text = text[: limit - 3].rstrip() + "..."
    return text


def parse_summary(text: str):
    matches = list(re.finditer(r"^Ran (\d+) tests in [^\n]+\n+((?:FAILED|OK)[^\n]*)$", text, re.M))
    if not matches:
        return None
    m = matches[-1]
    total = int(m.group(1))
    tail = m.group(2)
    failures = int((re.search(r"failures=(\d+)", tail) or [None, 0])[1] or 0)
    errors = int((re.search(r"errors=(\d+)", tail) or [None, 0])[1] or 0)
    skipped = int((re.search(r"skipped=(\d+)", tail) or [None, 0])[1] or 0)
    return {"total": total, "failures": failures, "errors": errors, "skipped": skipped, "tail": tail.strip()}


def parse_failures(text: str):
    headers = list(re.finditer(r"^(?:FAIL|ERROR): .*$", text, re.M))
    records = []
    for i, m in enumerate(headers):
        line = m.group(0)
        hm = re.match(r"^(FAIL|ERROR): (.*)$", line)
        if not hm:
            continue
        kind, rest = hm.groups()
        qm = re.search(r"\(([^()]+)\)", rest)
        qual = qm.group(1) if qm else rest
        module = qual.split(".")[0]
        end = headers[i + 1].start() if i + 1 < len(headers) else len(text)
        block = text[m.start():end]
        cut = block.find("\n----------------------------------------------------------------------\nRan ")
        if cut != -1:
            block = block[:cut]
        lines = [x.rstrip() for x in block.splitlines() if x.strip()]
        msgs = []
        for x in lines:
            if re.match(r"^[A-Za-z_][A-Za-z0-9_.]*(?:Error|Exception|Failure):", x):
                msgs.append(x)
            elif x in ("StopIteration", "KeyError", "IndexError", "TypeError", "ValueError", "AttributeError"):
                msgs.append(x)
        msg = msgs[-1] if msgs else ""
        if not msg:
            for cand in ("StopIteration", "IndexError: list index out of range", "ValueError: substring not found"):
                if cand in block:
                    msg = cand
                    break
        records.append({
            "kind": kind, "label": rest, "qual": qual, "module": module,
            "name": qual.split(".")[-1], "msg": msg, "block": block,
        })
    return records


def lane_for(rec):
    module = rec["module"]
    msg = rec["msg"]
    block = rec["block"]
    if module.startswith("test_card"):
        return "card"
    if module.startswith("test_pickaxe"):
        return "pickaxe"
    if module.startswith("test_map"):
        if module in NP66_MODULES:
            return "NPC"
        return "map"
    if module.startswith("test_npc"):
        return "NPC"
    if module == "test_world_pass2_round2":
        return "NPC"
    if module.startswith("test_world"):
        return "world"
    if module.startswith("test_movement") or module.startswith("test_move"):
        return "movement"
    if module in SPECIAL_LANES:
        return SPECIAL_LANES[module]
    if module == "test_walkaround_run4":
        return "card" if "GirlCompanions" in block else "map"
    return "suite"


def fault_for(rec):
    msg = rec["msg"].strip()
    block = rec["block"]
    if rec["kind"] == "ERROR" and not msg:
        lines = [x.strip() for x in block.splitlines() if x.strip()]
        msg = lines[-1] if lines else "error"
    if "attempt to index nil with 'Connect'" in msg:
        return "DeepWellClient test mock has no Connect on a signal."
    if "attempt to perform arithmetic (add) on nil" in msg:
        return "Luau spec fails with add on nil."
    if "StopIteration" in msg:
        return "Expected line or value not found (StopIteration)."
    if "substring not found" in msg:
        return "Expected old source line is missing from the current file."
    if "Regex didn't match" in msg:
        return "Expected source pattern is missing from the current file."
    if "unexpectedly None" in msg:
        tail = msg.split(":", 1)[1].strip() if ":" in msg else "required value missing"
        return short("Required value missing: " + tail)
    if "Lists differ" in msg:
        return "Actual list differs from the expected list."
    if "will not parse under" in msg:
        names = list(dict.fromkeys(re.findall(r"([A-Za-z0-9_]+\.luau)", block)))
        return short("Luau parse errors in " + ", ".join(names) + ".")
    if "cannot read the mouth Landing" in msg:
        return "Place contract cannot find the mouth Landing entry."
    if "the bag or a button breaks the UI contract" in msg:
        return "UI contract broken in the bag or a button."
    if "not found in" in msg:
        token = msg.split("not found in", 1)[0]
        token = token.split("AssertionError:", 1)[-1].strip()
        if token.startswith("b'") or token.startswith('b"') or len(token) > 60:
            return "Expected old source text is missing from the current file."
        token = token.strip("'\"")
        return short("Expected text is missing from current source: " + token)
    if "not less than" in msg:
        tail = msg.split(" : ", 1)[1] if " : " in msg else msg
        return short("Order check failed: " + tail)
    if " != " in msg and not re.match(r"^AssertionError: \d", msg):
        files = re.findall(r"([A-Za-z0-9_]+\.luau)", msg)
        src = files[-1] if files else ""
        if "must match its map copy" in msg or "map copy" in msg:
            return short("BETA and map copies differ" + (f" in {src}." if src else "."))
        if src:
            return f"Pinned source text differs in {src}."
        return "Pinned source text differs from the current source."
    if "spec.luau failed" in msg or ("spec.luau" in msg and "BAD" in block):
        for line in block.splitlines():
            if "BAD" in line:
                return short("Spec check failed: " + line.split("BAD", 1)[1].lstrip(" :"))
        return "Luau spec check failed."
    if "AssertionError: " in msg:
        rest = msg.split("AssertionError: ", 1)[1].strip()
        if " : " in rest:
            return short(rest.rsplit(" : ", 1)[1].strip())
        if "BAD " in rest:
            return short(rest.split("BAD", 1)[1].lstrip(" :"))
        if " != " in rest:
            return "Assertion value mismatch."
        return short(rest)
    if msg:
        return short(msg)
    return "Test error reported without a message."


def load_origin_failures():
    path = CAP / "origin-failures.txt"
    if not path.exists():
        return None
    return {line.strip() for line in read(path).splitlines() if line.strip() and not line.startswith("#")}


def build_rows(records, origin_set):
    rows = []
    for rec in records:
        qual = rec["qual"]
        at_origin = "yes" if qual in origin_set else "no"
        if rec["module"] in NP66_MODULES and "attempt to index nil with 'Connect'" in rec["msg"]:
            status = "regression (NPC 66)"
        elif at_origin == "yes":
            status = "at origin"
        else:
            status = "regression"
        rows.append({
            "test": rec["label"],
            "fault": fault_for(rec),
            "lane": lane_for(rec),
            "at_origin": at_origin,
            "status": status,
            "qual": qual,
            "module": rec["module"],
        })
    order = {lane: i for i, lane in enumerate(LANE_ORDER)}
    rows.sort(key=lambda r: (order.get(r["lane"], 99), r["module"], r["qual"], r["test"]))
    return rows


def lane_counts(rows):
    counts = collections.Counter(r["lane"] for r in rows)
    return {lane: counts.get(lane, 0) for lane in LANE_ORDER}


def section_rows(text: str, heading: str):
    lines = text.splitlines()
    start = None
    for i, line in enumerate(lines):
        if line.strip() == heading:
            start = i + 1
            break
    if start is None:
        return []
    rows = []
    header_seen = False
    for line in lines[start:]:
        if line.startswith("#"):
            break
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if all(set(c) <= set("-: ") for c in cells):
            continue
        if not header_seen:
            header_seen = True
            continue
        rows.append(cells)
    return rows


def check_page(page_path: Path, log_text: str):
    failures = []
    def need(cond, msg):
        if not cond:
            failures.append(msg)

    if not page_path.exists():
        return [f"page missing: {page_path}"]
    text = read(page_path)
    summary = parse_summary(log_text)
    if not summary:
        return ["cannot read Ran/FAILED summary from suite log"]
    records = parse_failures(log_text)
    expected_n = summary["failures"] + summary["errors"]
    need(len(records) == expected_n, f"log has {len(records)} failure blocks, summary says {expected_n}")
    origin_set = load_origin_failures()
    if origin_set is None:
        failures.append("captures/map-audit-pass70/origin-failures.txt is missing")
        origin_set = set()
    rows = build_rows(records, origin_set)

    # Fixed summary facts on the page.
    for needle in (
        "TEST ONLY",
        "python3 -m unittest discover -s scripts/test",
        "captures/map-audit-pass70/full-suite.log",
        f"Total tests: {summary['total']}",
        f"Failures: {summary['failures']}",
        f"Errors: {summary['errors']}",
        f"Skipped: {summary['skipped']}",
        f"Origin commit: {ORIGIN_COMMIT}",
        "NPC 66",
        "regression (NPC 66)",
        "at origin",
        "Lane rule",
    ):
        need(needle in text, f"page missing required text: {needle}")

    # Failure table must match regenerated rows exactly.
    doc_rows = section_rows(text, "## Failures")
    expected = [(r["test"], r["fault"], r["lane"], r["at_origin"], r["status"]) for r in rows]
    doc_tuples = [tuple(c[:5]) for c in doc_rows]
    need(len(doc_tuples) == len(expected), f"failure table has {len(doc_tuples)} rows, regenerated {len(expected)}")
    if doc_tuples != expected:
        shown = 0
        for i, (got, want) in enumerate(zip(doc_tuples, expected)):
            if got != want:
                failures.append(f"row {i + 1} mismatch: doc={got[:3]} want={want[:3]}")
                shown += 1
                if shown >= 8:
                    failures.append("...more row mismatches...")
                    break
        if len(doc_tuples) != len(expected):
            failures.append(f"row count differs: doc={len(doc_tuples)} real={len(expected)}")

    # Lane counts at the bottom must match.
    counts = lane_counts(rows)
    count_rows = section_rows(text, "## Count per lane")
    got_counts = {}
    for cells in count_rows:
        if len(cells) >= 2 and cells[0] != "Lane":
            try:
                got_counts[cells[0]] = int(cells[1])
            except ValueError:
                failures.append(f"bad count row: {cells}")
    for lane, count in counts.items():
        need(got_counts.get(lane) == count, f"lane count for {lane}: doc={got_counts.get(lane)} real={count}")
    need(got_counts.get("total") == len(rows), f"total count: doc={got_counts.get('total')} real={len(rows)}")
    return failures


def run_default_suite():
    r = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "scripts/test"],
        cwd=ROOT, capture_output=True, text=True, timeout=600,
    )
    return r.stdout + r.stderr


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check docs/SUITE-HEALTH.md against the real default suite run.")
    parser.add_argument("--page", default=str(DOC), help="page to check (default docs/SUITE-HEALTH.md)")
    parser.add_argument("--log", default=None, help="use a saved full-suite log instead of running discovery")
    args = parser.parse_args(argv)
    try:
        log_text = read(Path(args.log)) if args.log else run_default_suite()
        failures = check_page(Path(args.page), log_text)
    except Exception as exc:
        failures = [f"checker error: {exc}"]
    if failures:
        print("SUITE HEALTH CHECK FAILED")
        for item in failures[:25]:
            print(" - " + item)
        if len(failures) > 25:
            print(f" - ... {len(failures) - 25} more")
        return 1
    print("SUITE HEALTH CHECK OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
