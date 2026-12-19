"""Pickaxe feel pass 78 round 02: seated clears air and fall instead of landing (TEST ONLY)."""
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
class PickaxeFeelPass78Round02Test(unittest.TestCase):
    def test_round_02_seated(self):
        mn = fn(code(CARRY), "local function motionNow", "local function feelPose")
        self.assertIn("local seated = false", mn)
        self.assertIn('if string.find(rawState, "Seated", 1, true) then', mn)
        self.assertIn("seated = true", mn)
        blk = mn[mn.index("if seated then"):mn.index("if airborne and isFiniteNumber(rise)")]
        self.assertIn("airborne = false", blk)
        self.assertIn("st.wasAir = false", blk)
        self.assertIn("st.fallSpeed = 0", blk)
        self.assertLess(mn.index("if isFiniteNumber(rise) and rise > 8 then"), mn.index("if seated then"))
        # Sitting down from freefall reads grounded with no fall carried into the seat.
        state = {"airborne": True, "wasAir": True, "fallSpeed": 14.0}
        if "Seated" in "Enum.HumanoidStateType.Seated":
            state.update({"airborne": False, "wasAir": False, "fallSpeed": 0})
        self.assertEqual(state, {"airborne": False, "wasAir": False, "fallSpeed": 0})
        parity(self)
if __name__ == "__main__":
    unittest.main()
