"""Pickaxe feel pass 78 round 06: reset clears Backpack pickaxe flags (TEST ONLY)."""
from __future__ import annotations
import math, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
class PickaxeFeelPass78Round06Test(unittest.TestCase):
    def test_round_06_reset_backpack(self):
        rst = fn(code(CARRY), "function PickaxeCarry.reset()", "local function attachInCharacter")
        self.assertIn('local pack = player:FindFirstChildOfClass("Backpack")', rst)
        self.assertIn("if pack then", rst)
        self.assertIn('if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then', rst)
        self.assertIn("clearAttributes(nil, child)", rst)
        self.assertLess(rst.index("clearAttributes(current, child)"), rst.index('local pack = player:FindFirstChildOfClass("Backpack")'))
        self.assertLess(rst.index("local pack"), rst.index("clearAttributes(nil, child)"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
