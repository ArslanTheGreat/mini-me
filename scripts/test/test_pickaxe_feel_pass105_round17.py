"""Pickaxe feel pass 105 round 17: target 4: doc table lists each tier once with pitch, arc weight and effective arc numbers (TEST ONLY)."""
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
DOC = ROOT / "docs/PICKAXE-FEEL-PASS105.md"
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
    return s[i:] if j < 0 else s[i:j]
ROWS = [("wood", 0, 0, 1.00, 0.900), ("stone", 250, 20, 1.03, 0.874), ("copper", 650, 45, 1.07, 0.841), ("iron", 1600, 100, 1.11, 0.811), ("gold", 3800, 220, 1.15, 0.783), ("crystal", 9000, 500, 1.19, 0.756), ("obsidian", 21000, 1200, 1.24, 0.726), ("uranium", 48000, 3000, 1.28, 0.703)]
BORROW = {"wood": "starter", "stone": "starter", "copper": "steel", "iron": "steel", "gold": "titanium", "crystal": "titanium", "obsidian": "obsidian", "uranium": "void"}
def trail_width(i):
    return 1.00 + 0.50 * (i / 7)
def pitch_for(i):
    return min(1.08, max(0.96, 1.08 - (trail_width(i) - 1.00) * 0.24))
def arc_for(i):
    return min(1.3, max(1, 1 + (trail_width(i) - 1.00) * 0.40))
def missing_pass(keys, templates_missing):
    seen = []
    for key in keys:
        template = BORROW[key]
        if template in templates_missing and key not in seen:
            seen.append(key)
    return seen
class PickaxeFeelPass105Round17Test(unittest.TestCase):
    def test_round_17_doc_table(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_105", ct)
        self.assertIn("FEEL_PASS_105", jt)
        doc = txt(DOC)
        want_lines = [
            "| wood | 1 | 1.0000 | 1.08000 | - | 1.00000 | - | 2.0000 | 0.7400 | 0.1600 |",
            "| stone | 2 | 1.0714 | 1.06286 | -0.01714 | 1.02857 | +0.02857 | 2.0571 | 0.7611 | 0.1646 |",
            "| copper | 3 | 1.1429 | 1.04571 | -0.01714 | 1.05714 | +0.02857 | 2.1143 | 0.7823 | 0.1691 |",
            "| iron | 4 | 1.2143 | 1.02857 | -0.01714 | 1.08571 | +0.02857 | 2.1714 | 0.8034 | 0.1737 |",
            "| gold | 5 | 1.2857 | 1.01143 | -0.01714 | 1.11429 | +0.02857 | 2.2286 | 0.8246 | 0.1783 |",
            "| crystal | 6 | 1.3571 | 0.99429 | -0.01714 | 1.14286 | +0.02857 | 2.2857 | 0.8457 | 0.1829 |",
            "| obsidian | 7 | 1.4286 | 0.97714 | -0.01714 | 1.17143 | +0.02857 | 2.3429 | 0.8669 | 0.1874 |",
            "| uranium | 8 | 1.5000 | 0.96000 | -0.01714 | 1.20000 | +0.02857 | 2.4000 | 0.8880 | 0.1920 |",
        ]
        for line in want_lines:
            self.assertEqual(doc.count(line), 1, line)
        self.assertIn("Every tier has a distinct pitch", doc)
        self.assertIn("adjacent pitch difference is **0.01714**", doc)
        self.assertIn("pitch falls monotonically from wood 1.08000 to uranium 0.96000", doc)
        self.assertIn("arc weight rises monotonically from 1.00000 to 1.20000", doc)
        parity(self)
if __name__ == "__main__":
    unittest.main()
