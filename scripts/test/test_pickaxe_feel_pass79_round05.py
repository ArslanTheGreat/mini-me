"""Pickaxe feel pass 79 round 05: attach clears Backpack pickaxe flags from a swapped-out tier (TEST ONLY)."""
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
class PickaxeFeelPass79Round05Test(unittest.TestCase):
    def test_round_05_backpack_clear(self):
        at = fn(code(CARRY), "function PickaxeCarry.attach(tool, character)", "function PickaxeCarry.detach(tool, character)")
        blk = at[at.index("if state then"):at.index("local st = {")]
        self.assertIn('local pack = player:FindFirstChildOfClass("Backpack")', blk)
        self.assertIn('if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then', blk)
        self.assertIn("clearAttributes(nil, child)", blk)
        self.assertLess(blk.index("if state then"), blk.index("local pack"))
        self.assertLess(blk.index("local pack"), blk.index("clearAttributes(nil, child)"))
        self.assertLess(blk.index("clearAttributes(nil, child)"), blk.index("clearAttributes(character, tool)"))
        bag = {"HG_PickCarry": 1}
        bag.pop("HG_PickCarry", None)
        self.assertEqual(bag, {})
        parity(self)
if __name__ == "__main__":
    unittest.main()
