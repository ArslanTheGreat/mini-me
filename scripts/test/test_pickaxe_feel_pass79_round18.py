"""Pickaxe feel pass 79 round 18: initial character loop binds only pickaxes and swaps clean (TEST ONLY)."""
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
class PickaxeFeelPass79Round18Test(unittest.TestCase):
    def test_round_18_initial_loop(self):
        w = fn(code(CLIENT), "local function watchCharacter", "local remotes = ReplicatedStorage")
        blk = w[w.index("for _, child in ipairs(character:GetChildren()) do"):]
        self.assertIn('if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then', blk)
        self.assertIn("if state.tool ~= nil and state.tool ~= child then", blk)
        self.assertIn("releaseTool()", blk)
        self.assertIn("bindTool(child)", blk)
        self.assertIn("watchDestroy(child)", blk)
        self.assertLess(blk.index("releaseTool()"), blk.index("bindTool(child)"))
        self.assertLess(blk.index("bindTool(child)"), blk.index("watchDestroy(child)"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
