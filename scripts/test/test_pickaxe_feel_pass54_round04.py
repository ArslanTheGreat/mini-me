"""Pickaxe feel pass 54 round 04: air tuck rolls the pick head clear (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass54Round04Test(unittest.TestCase):
    def test_round_04_air_rest_roll(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.AIR_REST_ROLL = 0.018", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.AIR_REST_ROLL) ~= "number" and type(PickaxeCarry.AIR_REST_ROLL) ~= "string" then',
            "PickaxeCarry.AIR_REST_ROLL = nil",
            "local airRestRoll = tonumber(PickaxeCarry.AIR_REST_ROLL) or 0.018",
            "side = side + air * airRestRoll * carryWeight",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("lift = lift - airTuck * air"), feel.index("side = side + air * airRestRoll * carryWeight"))
        self.assertEqual(CARRY.read_bytes(), MAP.read_bytes(), "BETA and map PickaxeCarry must match")


if __name__ == "__main__":
    unittest.main()
