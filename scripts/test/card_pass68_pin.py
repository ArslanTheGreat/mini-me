"""Shared reads for Card Audit Pass 68: live wallet keys, award lands, old glimmer save and currency drift guard."""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass67_pin import (
    ROOT, ROSTER, MAP_ROSTER, ART, MAP_ART, CLIENT, MAP_CLIENT, SERVER, MAP_SERVER,
    COMP, MAP_COMP, TRUTH, MAP_TRUTH, GROUND_SERVER, MAP_GROUND_SERVER,
    between, read, mirror,
)
from card_pass59_pin import roster_rows

BETA = ROOT / "projects" / "hidden-gems-beta" / "src"
WALLET = BETA / "server" / "Wallet.luau"
MAP_WALLET = ROOT / "projects" / "hidden-gems" / "Server" / "Wallet.luau"
SAVE = BETA / "server" / "Save.luau"
MAP_SAVE = ROOT / "projects" / "hidden-gems" / "Server" / "Save.luau"
WALLET_LOGIC = BETA / "shared" / "WalletLogic.luau"
MAP_WALLET_LOGIC = ROOT / "projects" / "hidden-gems" / "Shared" / "WalletLogic.luau"
HUD_CLIENT = BETA / "client" / "HudClient.luau"
MAP_HUD_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "HudClient.luau"
CONFIG = BETA / "shared" / "Config.luau"
WALLET_HUD = BETA / "client" / "WalletHud.luau"
REPORT = ROOT / "docs" / "CARD-AUDIT-PASS68.md"

LANE = [ART, CLIENT, COMP, SERVER, TRUTH, GROUND_SERVER, ROSTER]
LANE_NAMES = ["CardArt.luau", "GirlCardsClient.luau", "GirlCompanions.luau", "GirlCards.luau",
              "FindTruth.luau", "FindGround.luau", "Roster.luau"]
OUTSIDE = [WALLET, SAVE, WALLET_LOGIC, CONFIG, HUD_CLIENT,
           BETA / "server" / "Guidance.luau", BETA / "server" / "DiverIntro.luau"]


def report_text(case) -> str:
    case.assertTrue(REPORT.is_file(), "docs/CARD-AUDIT-PASS68.md must exist with the pass 68 report")
    return read(REPORT)


def lane_glimmer_lines() -> list[tuple[str, int, str]]:
    out = []
    for path, label in zip(LANE, LANE_NAMES):
        for i, line in enumerate(read(path).splitlines(), 1):
            if re.search(r"glimmer", line, re.I):
                out.append((label, i, line.strip()))
    return out


def lane_exp_lines() -> list[tuple[str, int, str]]:
    out = []
    for path, label in zip(LANE, LANE_NAMES):
        for i, line in enumerate(read(path).splitlines(), 1):
            if re.search(r'Roster\.walletKeys|Roster\.firstFindAward|FIRST_FIND_|Wallet\.add|"exp"|\bEXP\b', line):
                out.append((label, i, line.strip()))
    return out


def outside_glimmer_lines() -> list[tuple[str, int, str]]:
    out = []
    for path in OUTSIDE:
        rel = path.relative_to(ROOT).as_posix()
        for i, line in enumerate(read(path).splitlines(), 1):
            if re.search(r"glimmer", line, re.I):
                out.append((rel, i, line.strip()))
    return out


def roster_wallet_keys() -> dict[str, str]:
    src = read(ROSTER)
    start = src.index("Roster.walletKeys = {") + len("Roster.walletKeys = {")
    end = src.index("}", start)
    return {k: v for k, v in re.findall(r'(\w+)\s*=\s*"([^"]+)"', src[start:end])}


def roster_first_find() -> dict[str, int]:
    src = read(ROSTER)
    start = src.index("Roster.firstFindAward = {") + len("Roster.firstFindAward = {")
    end = src.index("}", start)
    return {k: int(v) for k, v in re.findall(r"(\w+)\s*=\s*(\d+)", src[start:end])}


def wallet_logic_kinds() -> list[str]:
    src = read(WALLET_LOGIC)
    m = re.search(r"WalletLogic\.KINDS = \{([^}]*)\}", src)
    return re.findall(r'"([^"]+)"', m.group(1)) if m else []


def wallet_attrs() -> dict[str, str]:
    src = read(WALLET)
    m = re.search(r"local ATTR = \{([^}]*)\}", src)
    return {k: v for k, v in re.findall(r'(\w+)\s*=\s*"([^"]+)"', m.group(1))} if m else {}


def hud_sources() -> dict[str, list[str]]:
    src = read(HUD_CLIENT)
    block = between(src, "local CHIP_SOURCE = {", "local function read(name, fallback)")
    out = {}
    for m in re.finditer(r"(\w+)\s*=\s*\{([^}]*)\}", block):
        out[m.group(1)] = re.findall(r'"([^"]+)"', m.group(2))
    return out


def model_normalise(wallet: dict) -> dict:
    out = {"shards": 0, "exp": 0, "lumen": 0}
    for kind in ("shards", "exp", "lumen"):
        n = wallet.get(kind)
        if isinstance(n, (int, float)) and n == n and n > 0:
            out[kind] = int(n)
    return out


def model_wallet_add(wallet: dict, kind: str, amount: int) -> tuple[bool, int]:
    if kind not in wallet:
        return False, 0
    wallet[kind] = int(wallet[kind]) + int(amount)
    return True, wallet[kind]


def model_hydrate_old_save(data: dict) -> dict:
    wallet = dict(data.get("wallet") or {"shards": 0, "exp": 0, "lumen": 0})
    if wallet.get("exp") is None:
        old = wallet.get("glimmer")
        if isinstance(old, (int, float)) and old == old and old > 0:
            wallet["exp"] = int(old)
    legacy = data.get("glimmer")
    if isinstance(legacy, (int, float)) and legacy == legacy and legacy > 0:
        wallet["exp"] = max(int(wallet.get("exp") or 0), int(legacy))
    return model_normalise(wallet)


def model_hud_read(player_attrs: dict, name: str, sources: dict[str, list[str]]) -> int:
    for key in sources.get(name, [name]):
        v = player_attrs.get(key)
        if isinstance(v, (int, float)):
            return int(v)
    return 0


def model_take_and_read(attrs: dict, sources: dict[str, list[str]], save_mode: str = "new") -> tuple[dict, int]:
    wallet = {"shards": 0, "exp": 0, "lumen": 0}
    ok, _ = model_wallet_add(wallet, "shards", 25)
    ok2, _ = model_wallet_add(wallet, "exp", 3)
    if not (ok and ok2):
        raise AssertionError("award refused")
    attrs["W_Shards"] = wallet["shards"]
    attrs["W_EXP"] = wallet["exp"]
    if save_mode == "old":
        wallet = model_hydrate_old_save({"wallet": {"shards": 0, "glimmer": wallet["exp"], "lumen": 0}})
        attrs["W_EXP"] = wallet["exp"]
    return wallet, model_hud_read(attrs, "EXP", sources)
