"""Pickaxe feel pass 56 round 01: idle shoulder rest adds a slow twist (TEST ONLY)."""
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


class PickaxeFeelPass56Round01Test(unittest.TestCase):
    def test_round_01_idle_rest_twist(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_56 = 56", c)
        self.assertIn("PickaxeCarry.IDLE_REST_TWIST = 0.006", c)
        self.assertIn("PickaxeCarry.IDLE_REST_TWIST_RATE = 0.55", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.IDLE_REST_TWIST) ~= "number" and type(PickaxeCarry.IDLE_REST_TWIST) ~= "string" then',
            "local idleRestTwist = tonumber(PickaxeCarry.IDLE_REST_TWIST) or 0.006",
            "local idleRestTwistRate = tonumber(PickaxeCarry.IDLE_REST_TWIST_RATE) or 0.55",
            "bend = bend + math.sin(t * idleRestTwistRate) * idleRestTwist * carryWeight * driftCut",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("headLift = headLift + math.cos(t * idleRestNodRate) * idleRestNod * carryWeight * driftCut"), feel.index("bend = bend + math.sin(t * idleRestTwistRate) * idleRestTwist * carryWeight * driftCut"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes(), "BETA and map PickaxeJuice must match")
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes(), "BETA and map PickaxeJuiceClient must match")


if __name__ == "__main__":
    unittest.main()
