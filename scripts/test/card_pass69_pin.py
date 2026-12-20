"""Shared reads for Card Audit Pass 69: old save glimmer migration, visible card strings, legacy aliases and lumen drift."""
from __future__ import annotations

import copy
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass68_pin import (
    ROOT, BETA, ROSTER, MAP_ROSTER, ART, MAP_ART, CLIENT, MAP_CLIENT, SERVER, MAP_SERVER,
    COMP, MAP_COMP, TRUTH, MAP_TRUTH, GROUND_SERVER, MAP_GROUND_SERVER,
    WALLET, MAP_WALLET, SAVE, MAP_SAVE, WALLET_LOGIC, MAP_WALLET_LOGIC,
    HUD_CLIENT, MAP_HUD_CLIENT, CONFIG, WALLET_HUD, REPORT as REPORT68,
    LANE, LANE_NAMES, OUTSIDE, between, read, mirror, roster_rows,
    roster_wallet_keys, roster_first_find, wallet_logic_kinds, wallet_attrs, hud_sources,
    model_normalise, model_wallet_add, model_hud_read, model_hydrate_old_save as model_hydrate_wallet,
    lane_glimmer_lines, outside_glimmer_lines,
)

REPORT = ROOT / "docs" / "CARD-AUDIT-PASS69.md"
GUIDANCE = BETA / "server" / "Guidance.luau"
DIVER = BETA / "server" / "DiverIntro.luau"
MAP_GUIDANCE = ROOT / "projects" / "hidden-gems" / "Server" / "Guidance.luau"
MAP_DIVER = ROOT / "projects" / "hidden-gems" / "Server" / "DiverIntro.luau"


def report_text(case) -> str:
    case.assertTrue(REPORT.is_file(), "docs/CARD-AUDIT-PASS69.md must exist with the pass 69 report")
    return read(REPORT)


def model_save_hydrate(data: dict) -> dict:
    """Model Save.hydrate: copy profile, migrate glimmer once into exp, normalise, keep other fields."""
    p = copy.deepcopy(data)
    wallet = dict(p.get("wallet") or {"shards": 0, "exp": 0, "lumen": 0})
    if p.get("wallet") is None:
        wallet["shards"] = p.get("shards", p.get("dust", 0)) or 0
    if "exp" not in wallet:
        old = wallet.get("glimmer")
        if isinstance(old, (int, float)) and old == old and old not in (float("inf"), float("-inf")) and old > 0:
            wallet["exp"] = int(old)
    legacy = p.get("glimmer")
    if isinstance(legacy, (int, float)) and legacy == legacy and legacy not in (float("inf"), float("-inf")) and legacy > 0:
        wallet["exp"] = max(int(wallet.get("exp") or 0), int(legacy))
    wallet = model_normalise(wallet)
    p["wallet"] = wallet
    return p


def model_award(wallet: dict, award: dict) -> dict:
    """Model first-find award: shards and exp only; lumen must never change."""
    out = dict(wallet)
    ok1, _ = model_wallet_add(out, "shards", award.get("shards", 0))
    ok2, _ = model_wallet_add(out, "exp", award.get("exp", 0))
    if not (ok1 and ok2):
        raise AssertionError("award keys refused")
    return out


def quote_strings(path: Path) -> list[tuple[int, str]]:
    """Every double-quoted string literal with its line, including escaped content."""
    src = read(path)
    out = []
    for m in re.finditer(r'"((?:[^"\\]|\\.)*)"', src):
        line = src.count("\n", 0, m.start()) + 1
        out.append((line, m.group(1)))
    return out


def all_lane_strings() -> list[tuple[str, int, str]]:
    out = []
    for path, label in zip(LANE, LANE_NAMES):
        for line, text in quote_strings(path):
            out.append((label, line, text))
    return out


def visible_hit_strings() -> list[tuple[int, str]]:
    src = read(CLIENT)
    hits = []
    for i, line in enumerate(src.splitlines(), 1):
        if re.search(r'\.Text\s*=|revealChip\.Text|cinemaLine\.Text|findPromptLabel\.Text|detailTitle\.Text', line):
            hits.append((i, line.strip()))
    return hits


def legacy_lines(path: Path) -> list[tuple[int, str]]:
    out = []
    for i, line in enumerate(read(path).splitlines(), 1):
        if "glimmer" in line.lower():
            out.append((i, line.strip()))
    return out
