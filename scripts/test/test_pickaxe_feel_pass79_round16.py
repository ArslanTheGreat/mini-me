"""Pickaxe feel pass 79 round 16: late pickaxe removal releases the look when the bound tool is gone (TEST ONLY)."""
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
class PickaxeFeelPass79Round16Test(unittest.TestCase):
    def test_round_16_child_removed_stale(self):
        removed = fn(code(CLIENT), "keep(character.ChildRemoved:Connect(function(child)", "keep(character.AncestryChanged:Connect(function()")
        self.assertIn("if child == state.tool or (state.tool ~= nil and state.tool.Parent ~= character) then", removed)
        self.assertIn("releaseTool()", removed)
        self.assertIn('print("[Juice] pickaxe put away: hit juice cleared")', removed)
        self.assertLess(removed.index("state.tool.Parent ~= character"), removed.index("releaseTool()"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
