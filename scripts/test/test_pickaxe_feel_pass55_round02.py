"""Pickaxe feel pass 55 round 02: walk tips the pick head with each step (TEST ONLY)."""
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


class PickaxeFeelPass55Round02Test(unittest.TestCase):
    def test_round_02_walk_rest_tip(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.WALK_REST_TIP = 0.010", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.WALK_REST_TIP) ~= "number" and type(PickaxeCarry.WALK_REST_TIP) ~= "string" then',
            "local walkRestTip = tonumber(PickaxeCarry.WALK_REST_TIP) or 0.010",
            "headLift = headLift + walkWave * walkRestTip * pace * carryWeight",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("side = side - walkWave * walkRestSway * pace * carryWeight"), feel.index("headLift = headLift + walkWave * walkRestTip * pace * carryWeight"))
        self.assertLess(feel.index("headLift = headLift + walkWave * walkRestTip * pace * carryWeight"), feel.index("if type(PickaxeCarry.RUN_REST_BOB)"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes(), "BETA and map PickaxeJuice must match")
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes(), "BETA and map PickaxeJuiceClient must match")


if __name__ == "__main__":
    unittest.main()
