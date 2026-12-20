"""Shared reads and helpers for Card Audit Pass 76: Windows case names, ignored extras, contract constants and look proof."""
from __future__ import annotations

import ast
import math
import re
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

REPORT = ROOT / "docs" / "CARD-AUDIT-PASS76.md"
CAPTURES = ROOT / "captures" / "card-audit-pass76"
CARDART_MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
WHERE = ROOT / "docs" / "WHERE-WE-ARE.md"
QUEUE = ROOT / "plans" / "QUEUE-REPO.md"


def doc_text(case) -> str:
    case.assertTrue(REPORT.is_file(), "docs/CARD-AUDIT-PASS76.md must exist with the pass 76 report")
    return read(REPORT)


def capture(name: str) -> str:
    p = CAPTURES / name
    return read(p) if p.is_file() else ""


def _int_expr(expr: str) -> int:
    node = ast.parse(expr, mode="eval").body
    def ev(n):
        if isinstance(n, ast.Constant) and isinstance(n.value, int):
            return n.value
        if isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Mult, ast.Add, ast.Sub)):
            left, right = ev(n.left), ev(n.right)
            if isinstance(n.op, ast.Mult):
                return left * right
            if isinstance(n.op, ast.Add):
                return left + right
            return left - right
        raise ValueError("not a whole number expression")
    return int(ev(node))


def cardart_constants(path: Path | None = None) -> dict[str, int]:
    text = read(path or CARDART)
    out = {}
    for key in ("W", "H", "ART_MAX_BYTES"):
        m = re.search(rf"CardArt\.{key} = ([^\n]+)", text)
        if not m:
            continue
        try:
            out[key] = _int_expr(m.group(1).strip())
        except ValueError:
            pass
    return out


def roster_look_rows() -> list[dict[str, str]]:
    text = read(ROSTER)
    block = re.search(r"local ROWS = \{(.*?)\n\}", text, re.S).group(1)
    out = []
    for line in block.splitlines():
        if line.strip().startswith("{") and '"' in line:
            f = re.findall(r'"([^"]*)"', line)
            if len(f) >= 10:
                out.append({
                    "id": f[0], "name": f[1], "family": f[2], "rarity": f[3], "role": f[4],
                    "hair": f[6], "skin": f[7], "cloth": f[8], "style": f[9],
                })
    return out


def expected_look(row: dict[str, str]) -> str:
    style = {
        "long": f"long {row['hair']} hair",
        "braid": f"{row['hair']} hair in a braid",
        "tied": f"{row['hair']} hair tied back",
        "bob": f"{row['hair']} hair in a bob",
        "short": f"short {row['hair']} hair",
    }[row["style"]]
    return (f"{row['name']} is a {row['skin']}-skinned {row['role']} with {style}, "
            f"wearing {row['cloth']} cloth with {row['family']} trim, "
            f"shown as a calm portrait for her {row['rarity']} card.")
