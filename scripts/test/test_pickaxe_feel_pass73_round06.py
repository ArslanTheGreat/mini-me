"""Pickaxe feel pass 73 round 06: head swing cap in carry basis (TEST ONLY)."""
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
class PickaxeFeelPass73Round06Test(unittest.TestCase):
    def test_round_06_carry_head_cap(self) -> None:
        c = code(CARRY)
        for s in (
            "PickaxeCarry.CARRY_HEAD_CAP = 0.08",
            "local carryHeadCap = math.clamp(tonumber(PickaxeCarry.CARRY_HEAD_CAP) or 0.08, 0.02, 0.12)",
            "headLift = math.clamp(headLift, -carryHeadCap, carryHeadCap)",
            "headBack = math.clamp(headBack, -carryHeadCap, carryHeadCap)",
            "bend = math.clamp(bend, -carryHeadCap, carryHeadCap)",
        ):
            self.assertIn(s, c)
        fn = c[c.index("local function carryBasis"):c.index("local function canonicalShoulderC0")]
        self.assertLess(fn.index("local dip = if feel"), fn.index("local carryHeadCap"))
        self.assertLess(fn.index("bend = math.clamp(bend, -carryHeadCap, carryHeadCap)"), fn.index("headAxis = (headAxis + Vector3.new(bend, headLift, headBack)).Unit"))
        for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
            self.assertEqual(a.read_bytes(), b.read_bytes())
if __name__ == "__main__":
    unittest.main()
