"""Pickaxe feel pass 76 round 10: swing blend seconds guard and finite weight (TEST ONLY)."""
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
class PickaxeFeelPass76Round10Test(unittest.TestCase):
    def test_round_10_swing_blend_guard(self):
        s = fn(code(CARRY), "if type(PickaxeCarry.SWING_BLEND_SECONDS)", "if target == 0 and not swingingNow then")
        self.assertIn('if type(PickaxeCarry.SWING_BLEND_SECONDS) ~= "number" and type(PickaxeCarry.SWING_BLEND_SECONDS) ~= "string" then', s)
        self.assertIn("PickaxeCarry.SWING_BLEND_SECONDS = nil", s)
        self.assertIn("local swingBlend = math.clamp(tonumber(PickaxeCarry.SWING_BLEND_SECONDS) or 0.20, 0.08, 0.4)", s)
        self.assertIn("st.wasSwinging = true", s)
        self.assertIn("if not isFiniteNumber(st.weight) then", s)
        self.assertIn("st.weight = 0", s)
        self.assertLess(s.index("PickaxeCarry.SWING_BLEND_SECONDS = nil"), s.index("local swingBlend = math.clamp"))
        self.assertLess(s.index("st.wasSwinging = true"), s.index("if not isFiniteNumber(st.weight) then"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
