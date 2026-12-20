"""Shared reads and helpers for Card Audit Pass 75: artist art contract, dropped-art checker and scratch proof."""
from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REPORT = ROOT / "docs" / "CARD-AUDIT-PASS75.md"
CONTRACT = ROOT / "docs" / "CARD-ART-CONTRACT.md"
CHECKER = ROOT / "scripts" / "test" / "card_art_check.py"
STATUS = ROOT / "scripts" / "test" / "card_lane_status.py"
ROSTER = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Roster.luau"
CARDART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
HANDOFF = ROOT / "docs" / "BUCK-HANDOFF.md"
CURRENT = ROOT / "docs" / "CURRENT-STATE.md"
ASSETS = ROOT / "projects" / "hidden-gems-beta" / "assets" / "card-art"
CAPTURES = ROOT / "captures" / "card-audit-pass75"
FOLDER_TEXT = "projects/hidden-gems-beta/assets/card-art/"
CHECK_COMMAND = "python3 scripts/test/card_art_check.py"
STATUS_COMMAND = "python3 scripts/test/card_lane_status.py"
ART_W = 132
ART_H = 200
MAX_BYTES = 512 * 1024


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def doc_text(case) -> str:
    case.assertTrue(REPORT.is_file(), "docs/CARD-AUDIT-PASS75.md must exist with the pass 75 report")
    return read(REPORT)


def contract_text(case) -> str:
    case.assertTrue(CONTRACT.is_file(), "docs/CARD-ART-CONTRACT.md must exist with the artist contract")
    return read(CONTRACT)


def checker_text(case) -> str:
    case.assertTrue(CHECKER.is_file(), "scripts/test/card_art_check.py must exist with the dropped-art checker")
    return read(CHECKER)


def roster_ids() -> list[str]:
    text = read(ROSTER)
    block = re.search(r"local ROWS = \{(.*?)\n\}", text, re.S).group(1)
    return re.findall(r'^\s*\{\s*"([a-z]+)"', block, re.M)


def contract_rows(doc: str) -> dict[str, list[str]]:
    rows: dict[str, list[str]] = {}
    for line in doc.splitlines():
        if line.startswith("| ") and not line.startswith("| girl") and not line.startswith("|---"):
            parts = [p.strip() for p in line.strip("|").split("|")]
            if parts and parts[0] in roster_ids():
                rows[parts[0]] = parts
    return rows


def run_checker(folder: str | None, args: list[str] | None = None) -> subprocess.CompletedProcess[str]:
    cmd = [sys.executable, str(CHECKER)]
    if folder is not None:
        cmd.append(str(folder))
    if args:
        cmd.extend(args)
    return subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True, timeout=120)


def run_status() -> subprocess.CompletedProcess[str]:
    return subprocess.run([sys.executable, str(STATUS)], cwd=ROOT, text=True, capture_output=True, timeout=120)


def make_jpeg(width: int = ART_W, height: int = ART_H, extra: bytes = b"") -> bytes:
    """Build a small real baseline grayscale JPEG of the asked size using only the standard library."""
    blocks = ((width + 7) // 8) * ((height + 7) // 8)
    scan = b"\x00" * ((blocks * 2 + 7) // 8 + 1) + extra
    dqt = b"\xff\xdb\x00\x43\x00" + (b"\x01" * 64)
    sof = (b"\xff\xc0\x00\x0b\x08" + height.to_bytes(2, "big") + width.to_bytes(2, "big")
           + b"\x01\x01\x11\x00")
    dc_counts = bytes([1] + [0] * 15)
    ac_counts = bytes([1] + [0] * 15)
    dht_dc = b"\xff\xc4\x00\x14\x00" + dc_counts + b"\x00"
    dht_ac = b"\xff\xc4\x00\x14\x10" + ac_counts + b"\x00"
    sos = b"\xff\xda\x00\x08\x01\x01\x00\x00\x3f\x00"
    return b"\xff\xd8" + dqt + sof + dht_dc + dht_ac + sos + scan + b"\xff\xd9"


def write_art(folder: Path, girl: str, width: int = ART_W, height: int = ART_H, data: bytes | None = None,
              name: str | None = None) -> Path:
    path = folder / (name or f"{girl}.jpg")
    path.write_bytes(data if data is not None else make_jpeg(width, height))
    return path


def full_folder(folder: Path) -> None:
    for girl in roster_ids():
        write_art(folder, girl)


def capture(name: str) -> str:
    p = CAPTURES / name
    return read(p) if p.is_file() else ""
