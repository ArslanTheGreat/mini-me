"""Pickaxe feel pass 55 round 04: jump lifts the shoulder rest head (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
CARRY_MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JUICE_MAP = ROOT / "projects/hidden-gems/Shared/PickaxeJuice.luau"
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
CLIENT_MAP = ROOT / "projects/hidden-gems/Client/PickaxeJuiceClient.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass55Round04Test(unittest.TestCase):
    def test_round_04_air_rest_lift(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.AIR_REST_LIFT = 0.024", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.AIR_REST_LIFT) ~= "number" and type(PickaxeCarry.AIR_REST_LIFT) ~= "string" then',
            "local airRestLift = tonumber(PickaxeCarry.AIR_REST_LIFT) or 0.024",
            "headLift = headLift + air * airRestLift * carryWeight",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("side = side + air * airRestRoll * carryWeight"), feel.index("headLift = headLift + air * airRestLift * carryWeight"))
        self.assertLess(feel.index("headLift = headLift + air * airRestLift * carryWeight"), feel.index("side = side + strafeWave * strafeSway * carryWeight"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes(), "BETA and map PickaxeJuice must match")
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes(), "BETA and map PickaxeJuiceClient must match")


if __name__ == "__main__":
    unittest.main()
