"""Shared reads and helpers for Card Audit Pass 78: upload sheet, id apply script, coverage checker and status."""
from __future__ import annotations

import contextlib
import io
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass77_pin import (
    ROOT, MAP_DEST, BETA_DEST, HANDOFF, CURRENT, CONTRACT, STATUS, MAP_ART, CARDART, MAP_ROSTER,
    WHERE, QUEUE, LEDGER, BOARD, read, roster_ids, run_status, load_status_module,
)

BETA_IDS = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArtIds.luau"
MAP_IDS = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArtIds.luau"
UPLOAD = ROOT / "docs" / "CARD-ART-UPLOAD.md"
APPLY = ROOT / "scripts" / "test" / "card_art_ids_apply.py"
COVER = ROOT / "scripts" / "test" / "card_art_ids_check.py"
REPORT = ROOT / "docs" / "CARD-AUDIT-PASS78.md"
CAPTURES = ROOT / "captures" / "card-audit-pass78"
APPLY_COMMAND = "python3 scripts/test/card_art_ids_apply.py"
COVER_COMMAND = "python3 scripts/test/card_art_ids_check.py"


def parse_ids(path: Path) -> dict[str, str]:
    if not path.is_file():
        return {}
    text = read(path)
    block = text[text.index("return {") + len("return {"):text.rindex("}")]
    return {k: v for k, v in re.findall(r'^\s*([a-z]+)\s*=\s*"([^"]*)"', block, re.M)}


def missing_girls() -> list[str]:
    have = parse_ids(BETA_IDS)
    return [g for g in roster_ids() if g not in have]


def have_girls() -> list[str]:
    have = parse_ids(BETA_IDS)
    return [g for g in roster_ids() if g in have]


def upload_text(case) -> str:
    case.assertTrue(UPLOAD.is_file(), "docs/CARD-ART-UPLOAD.md must exist with the fill-in sheet")
    return read(UPLOAD)


def sheet_rows(path: Path | None = None) -> list[dict[str, str]]:
    p = path or UPLOAD
    if not p.is_file():
        return []
    rows = []
    for line in read(p).splitlines():
        if not line.startswith("|"):
            continue
        parts = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(parts) < 4 or parts[0] in ("girl", "girl id") or set(parts[0]) <= set("-: "):
            continue
        rows.append({"girl": parts[0], "file": parts[1], "current": parts[2], "new": parts[3]})
    return rows


def apply_text(case) -> str:
    case.assertTrue(APPLY.is_file(), "scripts/test/card_art_ids_apply.py must exist with the ids applier")
    return read(APPLY)


def cover_text(case) -> str:
    case.assertTrue(COVER.is_file(), "scripts/test/card_art_ids_check.py must exist with the coverage checker")
    return read(COVER)


def report_text(case) -> str:
    case.assertTrue(REPORT.is_file(), "docs/CARD-AUDIT-PASS78.md must exist with the pass 78 report")
    return read(REPORT)


def capture(name: str) -> str:
    p = CAPTURES / name
    return read(p) if p.is_file() else ""


def run_apply(args: list[str]) -> subprocess.CompletedProcess[str]:
    if not APPLY.is_file():
        return subprocess.CompletedProcess([sys.executable, str(APPLY)] + args, 2, "", "apply script missing")
    return subprocess.run([sys.executable, str(APPLY)] + args, cwd=ROOT, text=True, capture_output=True, timeout=120)


def run_cover(args: list[str]) -> subprocess.CompletedProcess[str]:
    if not COVER.is_file():
        return subprocess.CompletedProcess([sys.executable, str(COVER)] + args, 2, "", "coverage script missing")
    return subprocess.run([sys.executable, str(COVER)] + args, cwd=ROOT, text=True, capture_output=True, timeout=120)


def copy_ids(tmp: Path) -> tuple[Path, Path]:
    beta = tmp / "beta" / "CardArtIds.luau"
    mapd = tmp / "map" / "CardArtIds.luau"
    beta.parent.mkdir(parents=True, exist_ok=True)
    mapd.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(BETA_IDS, beta)
    shutil.copy2(MAP_IDS, mapd)
    return beta, mapd


def filled_sheet(tmp: Path, values: dict[str, str] | None = None, *, leave_blank: str | None = None,
                 duplicate: tuple[str, str] | None = None, invalid: tuple[str, str] | None = None) -> Path:
    text = read(UPLOAD)
    missing = missing_girls()
    assigned: dict[str, str] = values if values is not None else {
        g: str(910000000000000 + i) for i, g in enumerate(missing)
    }
    if duplicate:
        values = dict(assigned)
        values[duplicate[1]] = values[duplicate[0]]
        assigned = values
    if invalid:
        values = dict(assigned)
        values[invalid[0]] = invalid[1]
        assigned = values
    out = []
    for line in text.splitlines():
        if line.startswith("|"):
            parts = [x.strip() for x in line.strip().strip("|").split("|")]
            if len(parts) >= 4 and parts[0] in roster_ids():
                new = parts[3]
                if parts[0] in assigned:
                    new = "" if parts[0] == leave_blank else assigned[parts[0]]
                line = f"| {parts[0]} | {parts[1]} | {parts[2]} | {new} |"
        out.append(line)
    path = tmp / "filled-upload.md"
    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    return path


def load_apply_module():
    if str(APPLY.parent) not in sys.path:
        sys.path.insert(0, str(APPLY.parent))
    import card_art_ids_apply
    return card_art_ids_apply


def load_cover_module():
    if str(COVER.parent) not in sys.path:
        sys.path.insert(0, str(COVER.parent))
    import card_art_ids_check
    return card_art_ids_check
