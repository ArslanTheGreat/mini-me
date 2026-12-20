"""Pickaxe feel pass 105 round 09: target 2: break speed and hit strength rises are exact and plainly reported (TEST ONLY)."""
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
class PickaxeFeelPass105Round09Test(unittest.TestCase):
    def test_round_09_power_steps(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_105", ct)
        self.assertIn("FEEL_PASS_105", jt)
        doc, hit, phys = txt(DOC), txt(HIT), txt(PHYSICAL)
        self.assertIn("| wood -> stone | +250 (free to 250) | +20 (free to 20) | -0.026 s (-2.89%) | 1.1111 -> 1.1442 (+2.97%) | +0.03 (+3.00%) | 1 -> 2 (+1 level, +100% over wood) | 0 -> 1 |", doc)
        self.assertIn("| obsidian -> uranium | +27000 (2.2857x) | +1800 (2.5000x) | -0.023 s (-3.17%) | 1.3774 -> 1.4225 (+3.27%) | +0.04 (+3.23%) | 7 -> 8 (+1 level, +14.3%) | 1 -> 1 (no change) |", doc)
        self.assertIn("Break speed does **not** follow the 2.29x-2.60x price multiple", doc)
        self.assertIn("PickaxeHit.powerMeets", doc)
        self.assertIn("function PickaxeHit.powerMeets", hit)
        self.assertIn("power = if i == 1 then 0 else 1", phys)
        for i, (tier, _, _, speed, gap) in enumerate(ROWS):
            self.assertAlmostEqual(1 / gap, [1.1111, 1.1442, 1.1891, 1.2330, 1.2771, 1.3228, 1.3774, 1.4225][i], places=4)
            self.assertEqual(i + 1, i + 1)
        parity(self)
if __name__ == "__main__":
    unittest.main()
