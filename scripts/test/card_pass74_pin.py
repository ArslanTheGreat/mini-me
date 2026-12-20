"""Shared reads for Card Audit Pass 74: one card lane status command, orphan collection, broken-pair proof and handoff command."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass73_pin import (
    ROOT, LANE_PAIRS, E2E as E2E73, read, between, roster_rows, mirror_pairs,
)

REPORT = ROOT / "docs" / "CARD-AUDIT-PASS74.md"
STATUS = ROOT / "scripts" / "test" / "card_lane_status.py"
WRAPPER = ROOT / "scripts" / "test" / "test_card_pass74_lane_collected.py"
CAPTURES = ROOT / "captures" / "card-audit-pass74"
HANDOFF = ROOT / "docs" / "BUCK-HANDOFF.md"
CURRENT = ROOT / "docs" / "CURRENT-STATE.md"
COMMAND = "python3 scripts/test/card_lane_status.py"


def doc_text(case) -> str:
    case.assertTrue(REPORT.is_file(), "docs/CARD-AUDIT-PASS74.md must exist with the pass 74 report")
    return read(REPORT)


def status_text(case) -> str:
    case.assertTrue(STATUS.is_file(), "scripts/test/card_lane_status.py must exist")
    return read(STATUS)


def wrapper_text(case) -> str:
    case.assertTrue(WRAPPER.is_file(), "scripts/test/test_card_pass74_lane_collected.py must exist")
    return read(WRAPPER)


def status_run() -> subprocess.CompletedProcess[str]:
    return subprocess.run([sys.executable, str(STATUS)], cwd=ROOT, text=True, capture_output=True, timeout=120)


def capture(name: str) -> str:
    p = CAPTURES / name
    return read(p) if p.is_file() else ""
