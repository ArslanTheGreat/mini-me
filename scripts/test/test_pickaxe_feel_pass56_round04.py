"""Pickaxe feel pass 56 round 04: jumping drifts the pick head behind (TEST ONLY)."""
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


class PickaxeFeelPass56Round04Test(unittest.TestCase):
    def test_round_04_air_rest_drift(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.AIR_REST_DRIFT = 0.020", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.AIR_REST_DRIFT) ~= "number" and type(PickaxeCarry.AIR_REST_DRIFT) ~= "string" then',
            "local airRestDrift = tonumber(PickaxeCarry.AIR_REST_DRIFT) or 0.020",
            "headBack = headBack + air * airRestDrift * carryWeight",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("headLift = headLift + air * airRestLift * carryWeight"), feel.index("headBack = headBack + air * airRestDrift * carryWeight"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes(), "BETA and map PickaxeJuice must match")
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes(), "BETA and map PickaxeJuiceClient must match")


if __name__ == "__main__":
    unittest.main()
