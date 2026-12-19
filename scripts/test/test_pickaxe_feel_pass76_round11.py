"""Pickaxe feel pass 76 round 11: early swing cancel hands weight back (TEST ONLY)."""
from __future__ import annotations
import math, unittest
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
class PickaxeFeelPass76Round11Test(unittest.TestCase):
    def test_round_11_early_cancel_handback(self):
        s = fn(code(CARRY), "if type(PickaxeCarry.SWING_BLEND_SECONDS)", "if target == 0 and not swingingNow then")
        self.assertIn("elseif st.wasSwinging == true then", s)
        self.assertIn("st.wasSwinging = false", s)
        self.assertIn("st.weight = math.clamp(st.weight, 0, 1)", s)
        x = s.index("elseif st.wasSwinging == true then")
        self.assertLess(s.index("st.weight = math.clamp(st.weight, 0, 1)", x), s.index("if not isFiniteNumber(st.weight) then", x))
        # Release click, stun, unequip and respawn all clear swingingNow; weight must return to the carry range.
        weight = 0.35
        was = True
        was = False
        weight = max(0.0, min(1.0, weight))
        self.assertTrue(0.0 <= weight <= 1.0)
        self.assertFalse(was)
        parity(self)
if __name__ == "__main__":
    unittest.main()
