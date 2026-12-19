"""Pickaxe feel pass 80 round 09: Juice tierKeyOf matches exact ladder keys only (TEST ONLY)."""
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
class PickaxeFeelPass80Round09Test(unittest.TestCase):
    def test_round_09_juice_tier_key_of(self):
        c = code(CLIENT)
        self.assertIn("local function tierKeyOf(tool)", c)
        h = fn(c, "local function tierKeyOf(tool)", "local function tierKeyInHand()")
        self.assertIn('if not tool:IsA("Tool") or tool:GetAttribute("ToolId") ~= "pickaxe" then', h)
        self.assertIn('local raw = tool:GetAttribute("Tier")', h)
        self.assertIn('if type(raw) ~= "string" then', h)
        self.assertIn('if type(Juice.ORDER) ~= "table" then', h)
        self.assertIn("for _, key in ipairs(Juice.ORDER) do", h)
        self.assertIn("if key == raw then", h)
        self.assertNotIn("lower(", h)
        self.assertTrue(h.rstrip().endswith("return nil\nend"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
