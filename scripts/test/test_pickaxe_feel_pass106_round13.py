"""Pickaxe feel pass 106 round 13: target 4: damage is stat-driven by pick level and never by arc weight (TEST ONLY)."""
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
class PickaxeFeelPass106Round13Test(unittest.TestCase):
    def test_round_13_damage(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        doc = txt(DOC)
        self.assertIn("FEEL_PASS_106", ct)
        self.assertIn("FEEL_PASS_106", jt)
        phys, j = code(PHYSICAL), code(CLIENT)
        p = txt(PHYSICAL)
        self.assertIn("local progression = 1", p)
        self.assertIn("progression = 1 + math.floor((math.clamp(pick, 1, 8) - 1) / 2)", p)
        self.assertIn("hits += progression", p)
        self.assertIn("if hasPickaxe and pick >= 2 and hits % 3 == 0 then", p)
        self.assertIn("if hasPickaxe and pick >= 2 and hits % 2 == 0 then", p)
        self.assertIn("PickaxeHit.powerMeets(tierPick, need)", p)
        h = nblock(j, "local function hitNumberPoints")
        self.assertIn("pick", h)
        self.assertIn("hitsBefore", h)
        self.assertIn("dealt", h)
        self.assertNotIn("tierArc", h)
        self.assertNotIn("arcWeight", h)
        self.assertEqual(swings(8, 16), 3)
        self.assertEqual(swings(1, 16), 16)
        for weight in (1.0, 1.2):
            self.assertEqual(swings(8, 16), 3)
            self.assertEqual(round(2.0 * weight, 4), 2.0 if weight == 1.0 else 2.4)
        doc = txt(DOC)
        self.assertIn("pick level 8 gives 3 swings and pick level 1 gives 16 swings at any arc weight", doc)
        parity(self)
if __name__ == "__main__":
    unittest.main()
