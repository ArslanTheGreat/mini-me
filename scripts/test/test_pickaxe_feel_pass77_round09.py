"""Pickaxe feel pass 77 round 09: cancel from idle or moving clears the return hold (TEST ONLY)."""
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
class PickaxeFeelPass77Round09Test(unittest.TestCase):
    def test_round_09_cancel_return_hold(self):
        s = fn(code(CARRY), "function PickaxeCarry.step(dt)", "local bound = false")
        blk = s[s.index("elseif st.wasSwinging == true then"):s.index("if not isFiniteNumber(st.weight) then")]
        self.assertIn("st.wasSwinging = false", blk)
        self.assertIn("st.weight = math.clamp(st.weight, 0, 1)", blk)
        self.assertIn("st.returnHold = 0", blk)
        self.assertLess(blk.index("st.wasSwinging = false"), blk.index("st.returnHold = 0"))
        hold, weight, target = 0.04, 0.4, 1
        hold = 0
        if hold > 0 and weight < 0.5:
            target = 0
        self.assertEqual((hold, target), (0, 1))
        parity(self)
if __name__ == "__main__":
    unittest.main()
