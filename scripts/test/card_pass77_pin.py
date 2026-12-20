"""Shared reads and helpers for Card Audit Pass 77: install script, runtime proof, map copy and docs."""
from __future__ import annotations

import contextlib
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass75_pin import (
    ROOT, CONTRACT, CHECKER, STATUS, ROSTER, CARDART, HANDOFF, CURRENT, ASSETS,
    FOLDER_TEXT, CHECK_COMMAND, STATUS_COMMAND, ART_W, ART_H, MAX_BYTES,
    read, contract_text, checker_text, roster_ids, contract_rows, run_checker, run_status,
    make_jpeg, write_art, full_folder,
)

MAP_ROOT = ROOT / "projects" / "hidden-gems"
BETA_ROOT = ROOT / "projects" / "hidden-gems-beta"
MAP_ART = MAP_ROOT / "Shared" / "CardArt.luau"
MAP_ROSTER = MAP_ROOT / "Shared" / "Roster.luau"
MAP_DEST = MAP_ROOT / "assets" / "card-art"
BETA_DEST = ASSETS
INSTALL = ROOT / "scripts" / "test" / "card_art_install.py"
RUNTIME_PROOF = ROOT / "scripts" / "test" / "card_art_runtime_proof.py"
REPORT = ROOT / "docs" / "CARD-AUDIT-PASS77.md"
CAPTURES = ROOT / "captures" / "card-audit-pass77"
WHERE = ROOT / "docs" / "WHERE-WE-ARE.md"
QUEUE = ROOT / "plans" / "QUEUE-REPO.md"
LEDGER = ROOT / "docs" / "PROOF-LEDGER.md"
BOARD = ROOT / "BOARD-BUFFY.md"
INSTALL_COMMAND = "python3 scripts/test/card_art_install.py"


def install_text(case) -> str:
    case.assertTrue(INSTALL.is_file(), "scripts/test/card_art_install.py must exist with the art installer")
    return read(INSTALL)


def runtime_text(case) -> str:
    case.assertTrue(RUNTIME_PROOF.is_file(), "scripts/test/card_art_runtime_proof.py must exist with the runtime proof")
    return read(RUNTIME_PROOF)


def report_text(case) -> str:
    case.assertTrue(REPORT.is_file(), "docs/CARD-AUDIT-PASS77.md must exist with the pass 77 report")
    return read(REPORT)


def capture(name: str) -> str:
    p = CAPTURES / name
    return read(p) if p.is_file() else ""


def run_install(args: list[str], cwd: Path | None = None) -> subprocess.CompletedProcess[str]:
    if not INSTALL.is_file():
        return subprocess.CompletedProcess([sys.executable, str(INSTALL)] + args, 2, "", "install script missing")
    return subprocess.run([sys.executable, str(INSTALL)] + args, cwd=cwd or ROOT,
                          text=True, capture_output=True, timeout=120)


def stage_dests(tmp: Path) -> tuple[Path, Path]:
    return tmp / "beta" / "assets" / "card-art", tmp / "map" / "assets" / "card-art"


def files_in(folder: Path) -> list[str]:
    if not folder.is_dir():
        return []
    return sorted(p.name for p in folder.iterdir() if p.is_file())


def load_install_module():
    if str(INSTALL.parent) not in sys.path:
        sys.path.insert(0, str(INSTALL.parent))
    import card_art_install
    return card_art_install


def load_status_module():
    if str(STATUS.parent) not in sys.path:
        sys.path.insert(0, str(STATUS.parent))
    import card_lane_status
    return card_lane_status
