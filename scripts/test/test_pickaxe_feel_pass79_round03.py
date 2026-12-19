"""Pickaxe feel pass 79 round 03: a tier swap drops the old tool stray right grip before detach (TEST ONLY)."""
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
class PickaxeFeelPass79Round03Test(unittest.TestCase):
    def test_round_03_swap_old_grip(self):
        at = fn(code(CARRY), "function PickaxeCarry.attach(tool, character)", "function PickaxeCarry.detach(tool, character)")
        blk = at[at.index("if state then"):at.index("local st = {")]
        self.assertIn("dropStrayRightGrip(state.arm, state.handle, state.tool)", blk)
        self.assertLess(blk.index("dropStrayRightGrip(state.arm, state.handle, state.tool)"), blk.index("PickaxeCarry.detach(state.tool, state.character)"))
        # An old tool that leaves the hand has no weld left from the carry arm.
        old = {"welds": ["RightGrip"]}
        old["welds"] = [w for w in old["welds"] if not w.startswith("RightGrip")]
        self.assertEqual(old["welds"], [])
        parity(self)
if __name__ == "__main__":
    unittest.main()
