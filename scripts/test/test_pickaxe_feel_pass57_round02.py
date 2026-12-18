"""Pickaxe feel pass 57 round 02: walking rolls the pick head with each step (TEST ONLY)."""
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


class PickaxeFeelPass57Round02Test(unittest.TestCase):
    def test_round_02_walk_rest_roll(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.WALK_REST_ROLL = 0.012", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.WALK_REST_ROLL) ~= "number" and type(PickaxeCarry.WALK_REST_ROLL) ~= "string" then',
            "local walkRestRoll = tonumber(PickaxeCarry.WALK_REST_ROLL) or 0.012",
            "headBack = headBack + math.abs(walkWave) * walkRestRoll * pace * carryWeight",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("back = back + walkWave * walkRestLag * pace * carryWeight"), feel.index("headBack = headBack + math.abs(walkWave) * walkRestRoll * pace * carryWeight"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes(), "BETA and map PickaxeJuice must match")
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes(), "BETA and map PickaxeJuiceClient must match")


if __name__ == "__main__":
    unittest.main()
