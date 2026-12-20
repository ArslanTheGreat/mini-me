"""Pass 68 currency drift guard: award key, wallet, save and HUD read must agree."""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass68_pin import (
    ROSTER, SERVER, WALLET, SAVE, WALLET_LOGIC, HUD_CLIENT, CONFIG, read, between,
)


def snapshot() -> dict[str, str]:
    return {
        "roster": read(ROSTER),
        "server": read(SERVER),
        "wallet": read(WALLET),
        "save": read(SAVE),
        "logic": read(WALLET_LOGIC),
        "hud": read(HUD_CLIENT),
        "config": read(CONFIG),
    }


def errors(texts: dict[str, str] | None = None) -> list[str]:
    t = texts if texts is not None else snapshot()
    out = []
    roster = t.get("roster", "")
    server = t.get("server", "")
    wallet = t.get("wallet", "")
    save = t.get("save", "")
    logic = t.get("logic", "")
    hud = t.get("hud", "")
    config = t.get("config", "")

    if 'Roster.walletKeys = { shards = "shards", exp = "exp", lumen = "lumen" }' not in roster:
        out.append("Roster.walletKeys is not the single currency key source")
    if "Roster.firstFindAward = { shards = 25, exp = 3 }" not in roster:
        out.append("Roster.firstFindAward is not the single award value source")
    if "local FIRST_FIND_SHARDS = Roster.firstFindAward.shards" not in server:
        out.append("GirlCards first find shards value does not use Roster.firstFindAward")
    if "local FIRST_FIND_EXP = Roster.firstFindAward.exp" not in server:
        out.append("GirlCards first find exp value does not use Roster.firstFindAward")
    if 'Wallet.add(player, Roster.walletKeys.shards, FIRST_FIND_SHARDS, source)' not in server:
        out.append("GirlCards shards award does not use Roster.walletKeys.shards")
    if 'Wallet.add(player, Roster.walletKeys.exp, FIRST_FIND_EXP, source)' not in server:
        out.append("GirlCards exp award does not use Roster.walletKeys.exp")
    if re.search(r"Roster\.walletKeys\.lumen|Wallet\.add\([^\n]*lumen", server):
        out.append("GirlCards award must never touch lumen")
    if server.count("Wallet.add(player, Roster.walletKeys.") != 2:
        out.append("GirlCards first find must award exactly two keys: shards and exp")
    if re.search(r'Wallet\.add\(player,\s*"', server):
        out.append("GirlCards has a hardcoded Wallet.add currency key")
    if re.search(r"glimmer", between(server, "-- Pass 59: first find pays Shards and EXP through the Wallet once.", "function Cards.meet(player: Player, girlId: string)"), re.I):
        out.append("GirlCards award still names Glimmer")

    if 'WalletLogic.KINDS = { "shards", "exp", "lumen" }' not in logic:
        out.append("WalletLogic.KINDS does not hold shards, exp, lumen")
    if 'WalletLogic.NAMES = { shards = "Shards", exp = "EXP", lumen = "Lumen" }' not in logic:
        out.append("WalletLogic.NAMES does not name shards, exp and lumen")
    if 'return { shards = 0, exp = 0, lumen = 0 }' not in logic:
        out.append("WalletLogic.blank does not hold all three keys")
    if 'for _, kind in ipairs(WalletLogic.KINDS) do' not in logic:
        out.append("WalletLogic.normalise does not loop all KINDS")
    if "glimmer" in between(logic, "local WalletLogic = {}", "function WalletLogic.balance").lower():
        out.append("WalletLogic active keys still mention glimmer")

    if 'local ATTR = { shards = "W_Shards", exp = "W_EXP", lumen = "W_Lumen" }' not in wallet:
        out.append("Wallet ATTR does not map shards, exp and lumen to W_Shards, W_EXP and W_Lumen")
    if 'return { shards = 0, exp = 0, lumen = 0 }' not in wallet:
        out.append("Wallet.ensure fallback does not hold all three keys")
    if 'if ok and kind == "exp" then' not in wallet:
        out.append("Wallet.add does not mirror the exp key")
    if 'player:SetAttribute(ATTR[kind], wallet[kind])' not in wallet:
        out.append("Wallet.push does not set ATTR for each live kind")
    if "W_Glimmer" in wallet or "W_Glimmer" in save or "W_Glimmer" in hud:
        out.append("live code still reads or writes W_Glimmer")

    if "wallet = { shards = 0, exp = 0, lumen = 0 }" not in save:
        out.append("Save blank wallet does not use exp")
    if "local old = p.wallet.glimmer" not in save or "p.wallet.exp = math.floor(old)" not in save:
        out.append("Save hydrate no longer migrates old wallet.glimmer into exp")
    if "p.glimmer" not in save or "p.wallet.exp = math.max(tonumber(p.wallet.exp) or 0, math.floor(p.glimmer))" not in save:
        out.append("Save hydrate no longer migrates old top-level glimmer into exp")
    if 'player:SetAttribute("W_Shards", p.wallet.shards or 0)' not in save:
        out.append("Save push does not publish W_Shards from p.wallet.shards")
    if 'player:SetAttribute("W_EXP", p.wallet.exp or 0)' not in save:
        out.append("Save push does not publish W_EXP from p.wallet.exp")
    if 'player:SetAttribute("W_Lumen", p.wallet.lumen or 0)' not in save:
        out.append("Save push does not publish W_Lumen from p.wallet.lumen")

    if not re.search(r'Shards\s*=\s*\{\s*"W_Shards",\s*"BETA_Shards",\s*"Shards"', hud):
        out.append("HUD CHIP_SOURCE Shards does not keep the W_Shards read chain")
    if not re.search(r'EXP\s*=\s*\{\s*"W_EXP"', hud):
        out.append("HUD CHIP_SOURCE EXP does not read W_EXP first")
    if not re.search(r'EXP\s*=\s*\{\s*"W_EXP",\s*"BETA_EXP",\s*"EXP"', hud):
        out.append("HUD CHIP_SOURCE EXP does not keep the W_EXP read chain")
    if not re.search(r'Lumen\s*=\s*\{\s*"W_Lumen",\s*"BETA_Lumen",\s*"Lumen"', hud):
        out.append("HUD CHIP_SOURCE Lumen does not keep the W_Lumen read chain")
    if "expPerSeamCut" not in config:
        out.append("Config seam cut no longer uses exp")
    if "glimmerPerSeamCut" in config:
        out.append("Config still has an active glimmer seam cut key")
    return out


if __name__ == "__main__":
    bad = errors()
    if bad:
        print("\n".join("DRIFT: " + line for line in bad))
        sys.exit(1)
    print("CURRENCY GUARD OK")
