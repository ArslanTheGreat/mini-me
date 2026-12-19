"""Pickaxe feel pass 78 round 14: tool left the character clears the hit look at once (TEST ONLY)."""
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
class PickaxeFeelPass78Round14Test(unittest.TestCase):
    def test_round_14_impact_tool_left(self):
        on = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        self.assertIn("if state.tool.Parent ~= character then", on)
        blk = on[on.index("if state.tool.Parent ~= character then"):on.index("local now = os.clock()")]
        self.assertIn("state.tool = nil", blk)
        self.assertLess(blk.index("state.tool = nil"), blk.index("clearLook()"))
        self.assertIn("return", blk)
        parity(self)
if __name__ == "__main__":
    unittest.main()
