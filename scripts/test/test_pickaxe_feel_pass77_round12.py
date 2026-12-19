"""Pickaxe feel pass 77 round 12: arc side follows the sweep sign (TEST ONLY)."""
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
class PickaxeFeelPass77Round12Test(unittest.TestCase):
    def test_round_12_side_follows_sweep(self):
        sl = fn(code(CLIENT), "local function slash", "local function sparks")
        a = sl.index("local arcSide = finiteNumber(arc and arc.side, 0)")
        b = sl.index("local arcLift = finiteNumber(arc and arc.lift, 0)")
        blk = sl[a:b]
        self.assertIn("if sweep < 0 and arcSide > 0 then", blk)
        self.assertIn("arcSide = -arcSide", blk)
        self.assertIn("elseif sweep > 0 and arcSide < 0 then", blk)
        def align(sweep, side):
            if sweep < 0 and side > 0: side = -side
            elif sweep > 0 and side < 0: side = -side
            return side
        self.assertEqual(align(-1, 0.28), -0.28)
        self.assertEqual(align(1, -0.28), 0.28)
        self.assertEqual(align(-1, -0.28), -0.28)
        self.assertEqual(align(1, 0.28), 0.28)
        self.assertEqual(align(0, 0), 0)
        parity(self)
if __name__ == "__main__":
    unittest.main()
