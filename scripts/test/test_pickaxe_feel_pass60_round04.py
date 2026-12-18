"""Pickaxe feel pass 60 round 04: jumping drifts the pick head slightly to the side (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
CARRY_MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass60Round04Test(unittest.TestCase):
    def test_round_04_air_rest_side(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_60 = 60", c)
        self.assertIn("PickaxeCarry.AIR_REST_SIDE = 0.014", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.AIR_REST_SIDE) ~= "number" and type(PickaxeCarry.AIR_REST_SIDE) ~= "string" then',
            "local airRestSide = tonumber(PickaxeCarry.AIR_REST_SIDE) or 0.014",
            "side = side - air * airRestSide * carryWeight",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("headBack = headBack - air * airRestTip * carryWeight"), feel.index("side = side - air * airRestSide * carryWeight"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")


if __name__ == "__main__":
    unittest.main()
