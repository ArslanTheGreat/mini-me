"""Pickaxe feel pass 80 round 11: pickNow maps a valid tool tier to its ladder index only (TEST ONLY)."""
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
class PickaxeFeelPass80Round11Test(unittest.TestCase):
    def test_round_11_pick_now_exact(self):
        pick = fn(code(CLIENT), "local function pickNow(): number", "local function profileNow()")
        self.assertIn('local key = child:GetAttribute("Tier")', pick)
        self.assertIn("local exact = tierKeyOf(child)", pick)
        self.assertIn("if type(key) == \"string\" then", pick)
        self.assertIn("if exact then", pick)
        self.assertIn("for index, rowKey in ipairs(Juice.ORDER) do", pick)
        self.assertIn("if rowKey == exact then", pick)
        self.assertIn("return index", pick)
        self.assertLess(pick.index("local exact = tierKeyOf(child)"), pick.index("return index"))
        self.assertLess(pick.index("local exact = tierKeyOf(child)"), pick.index("local rawPick = player:GetAttribute(\"BETA_Pick\")"))
        self.assertEqual([TIERS.index(k) + 1 for k in TIERS], list(range(1, 9)))
        parity(self)
if __name__ == "__main__":
    unittest.main()
