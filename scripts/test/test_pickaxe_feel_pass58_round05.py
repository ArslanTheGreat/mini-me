"""Pickaxe feel pass 58 round 05: landing tips the pick head forward through the settle (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
CARRY_MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass58Round05Test(unittest.TestCase):
    def test_round_05_land_rest_tip(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_58 = 58", c)
        self.assertIn("PickaxeCarry.LAND_REST_TIP = 0.008", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.LAND_REST_TIP) ~= "number" and type(PickaxeCarry.LAND_REST_TIP) ~= "string" then',
            "local landRestTip = tonumber(PickaxeCarry.LAND_REST_TIP) or 0.008",
            "headLift = headLift + math.sin(land * math.pi) * landRestTip * carryWeight",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("lift = lift + math.sin(land * math.pi * 2) * landRestSettle * carryWeight"), feel.index("headLift = headLift + math.sin(land * math.pi) * landRestTip * carryWeight"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")


if __name__ == "__main__":
    unittest.main()
