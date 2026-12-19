"""Pickaxe feel pass 81 round 03: Carry swing cancel sends the swing reset after the cancel fields clear (TEST ONLY)."""
from __future__ import annotations
import re, unittest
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
class PickaxeFeelPass81Round03Test(unittest.TestCase):
    def test_round_03_carry_cancel_reset(self):
        c = code(CARRY)
        blk = fn(c, "elseif st.wasSwinging == true then", "if not isFiniteNumber(st.weight) then")
        self.assertIn("st.wasSwinging = false", blk)
        self.assertIn("st.returnHold = 0", blk)
        self.assertIn('character:SetAttribute("HG_PickSwingReset", os.clock())', blk)
        self.assertLess(blk.index("st.wasSwinging = false"), blk.index("st.returnHold = 0"))
        self.assertLess(blk.index("st.returnHold = 0"), blk.index('character:SetAttribute("HG_PickSwingReset", os.clock())'))
        parity(self)
if __name__ == "__main__":
    unittest.main()
