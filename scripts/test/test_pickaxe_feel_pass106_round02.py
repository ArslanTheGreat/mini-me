"""Pickaxe feel pass 106 round 02: target 1: live ladder rows and step table match exact numbers in the doc (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIP = BETA / "shared/PickaxeClip.luau"
MINELIFE = BETA / "client/MineLifeClient.luau"
PICKAXE = BETA / "shared/Pickaxe.luau"
LADDER = BETA / "shared/PickaxeLadder.luau"
TIERS = BETA / "shared/PickaxeTiers.luau"
TOOLS = BETA / "shared/Tools.luau"
SAVE = BETA / "server/Save.luau"
CONFIG = BETA / "shared/Config.luau"
PHYSICAL = BETA / "server/PhysicalMining.luau"
HIT = BETA / "shared/PickaxeHit.luau"
DOC = ROOT / "docs/PICKAXE-FEEL-PASS106.md"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def txt(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def block(s, start, end):
    i = s.index(start)
    return s[i:s.index(end, i + len(start))]
def nblock(s, start):
    i = s.index(start)
    j = s.find("\nlocal function ", i + len(start))
    jf = s.find("\nfunction ", i + len(start))
    if j < 0 or (jf >= 0 and jf < j):
        j = jf
    return s[i:] if j < 0 else s[i:j]
ROWS = [("wood", 0, 0, 1.00, 0.900), ("stone", 250, 20, 1.03, 0.874), ("copper", 650, 45, 1.07, 0.841), ("iron", 1600, 100, 1.11, 0.811), ("gold", 3800, 220, 1.15, 0.783), ("crystal", 9000, 500, 1.19, 0.756), ("obsidian", 21000, 1200, 1.24, 0.726), ("uranium", 48000, 3000, 1.28, 0.703)]
MATCH_GAPS = [0.900, 0.874, 0.33615, 0.13656, 0.05750, 0.02428, 0.01040, 0.00455]
def swings(pick, needed):
    hits = 0; n = 0
    while hits < needed and n < 100:
        n += 1
        progression = 1 + ((max(1, min(8, pick)) - 1) // 2)
        hits += progression
        if pick >= 2 and hits % 3 == 0:
            hits += 1
        if pick >= 2 and hits % 2 == 0:
            hits += 1
        hits = min(hits, needed)
    return n
class PickaxeFeelPass106Round02Test(unittest.TestCase):
    def test_round_02_ladder_table(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        doc = txt(DOC)
        self.assertIn("FEEL_PASS_106", ct)
        self.assertIn("FEEL_PASS_106", jt)
        ladder = txt(LADDER)
        for tier, price, exp, speed, gap in ROWS:
            self.assertIn(f"price = {price}, exp = {exp}, speed = {speed:.2f}, gap = {gap:.3f}", ladder)
        for line in (
            "| wood -> stone | +250 (free to 250) | no finite match (0 has no multiple) | no finite value | 0.900 -> 0.874 s | 1.1111 -> 1.1442 (+2.97%) | 1.00 -> 1.03 (+3.00%) |",
            "| stone -> copper | +400 (2.6000x) | +160.00% (2.6000x) | 0.33615 s (0.874 / 2.6) | 0.874 -> 0.841 s | 1.1442 -> 1.1891 (+3.92%) | 1.03 -> 1.07 (+3.88%) |",
            "| copper -> iron | +950 (2.4615x) | +146.15% (2.4615x) | 0.13656 s (0.33615 / 2.4615) | 0.841 -> 0.811 s | 1.1891 -> 1.2330 (+3.70%) | 1.07 -> 1.11 (+3.74%) |",
            "| iron -> gold | +2200 (2.3750x) | +137.50% (2.3750x) | 0.05750 s (0.13656 / 2.375) | 0.811 -> 0.783 s | 1.2330 -> 1.2771 (+3.58%) | 1.11 -> 1.15 (+3.60%) |",
            "| gold -> crystal | +5200 (2.3684x) | +136.84% (2.3684x) | 0.02428 s (0.05750 / 2.3684) | 0.783 -> 0.756 s | 1.2771 -> 1.3228 (+3.57%) | 1.15 -> 1.19 (+3.48%) |",
            "| crystal -> obsidian | +12000 (2.3333x) | +133.33% (2.3333x) | 0.01040 s (0.02428 / 2.3333) | 0.756 -> 0.726 s | 1.3228 -> 1.3774 (+4.13%) | 1.19 -> 1.24 (+4.20%) |",
            "| obsidian -> uranium | +27000 (2.2857x) | +128.57% (2.2857x) | 0.00455 s (0.01040 / 2.2857) | 0.726 -> 0.703 s | 1.3774 -> 1.4225 (+3.27%) | 1.24 -> 1.28 (+3.23%) |",
        ):
            self.assertIn(line, doc)
        parity(self)
if __name__ == "__main__":
    unittest.main()
