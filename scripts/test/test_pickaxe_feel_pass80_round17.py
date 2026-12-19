"""Pickaxe feel pass 80 round 17: dark tier check still names only obsidian and uranium (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
LADDER = BETA / "shared/PickaxeLadder.luau"
TIERS = ["wood", "stone", "copper", "iron", "gold", "crystal", "obsidian", "uranium"]
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
def ladder_keys():
    raw = LADDER.read_text(encoding="utf-8")
    return re.findall(r'key = "([a-z]+)"', raw)
class PickaxeFeelPass80Round17Test(unittest.TestCase):
    def test_round_17_dark_tier(self):
        c = code(CLIENT)
        helper = c[c.index("local function isDarkTier"):c.index("local function isDarkTier") + 180]
        self.assertIn("local key = profileNow().key", helper)
        self.assertIn('return key == "obsidian" or key == "uranium"', helper)
        def dark(key):
            return key == "obsidian" or key == "uranium"
        self.assertEqual([k for k in TIERS if dark(k)], ["obsidian", "uranium"])
        self.assertLess(c.index("local function profileNow"), c.index("local function isDarkTier"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
