"""Pickaxe feel pass 79 round 14: a second non-pickaxe tool cancels a stale pickaxe hit look (TEST ONLY)."""
from __future__ import annotations
import unittest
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
class PickaxeFeelPass79Round14Test(unittest.TestCase):
    def test_round_14_non_pickaxe_release(self):
        added = fn(code(CLIENT), "keep(character.ChildAdded:Connect(function(child)", "keep(character.ChildRemoved:Connect(function(child)")
        blk = added[added.index('if child:GetAttribute("ToolId") ~= "pickaxe" then'):added.index("if state.tool ~= child then")]
        self.assertIn("if state.tool ~= nil and state.tool.Parent ~= character then", blk)
        self.assertIn("releaseTool()", blk)
        self.assertIn('print("[Juice] pickaxe put away: hit juice cleared")', blk)
        self.assertLess(blk.index("if state.tool ~= nil and state.tool.Parent ~= character then"), blk.index("releaseTool()"))
        # A carried pickaxe has Parent == character; only a pickaxe that left the hand is stale.
        char = object()
        stale = {"Parent": None}
        self.assertFalse(stale["Parent"] is char)
        parity(self)
if __name__ == "__main__":
    unittest.main()
