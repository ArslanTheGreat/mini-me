"""Pickaxe feel pass 58 round 04: jumping tucks the pick slightly lower to clear the shoulder (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
CARRY_MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass58Round04Test(unittest.TestCase):
    def test_round_04_air_rest_tuck(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_58 = 58", c)
        self.assertIn("PickaxeCarry.AIR_REST_TUCK = 0.016", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.AIR_REST_TUCK) ~= "number" and type(PickaxeCarry.AIR_REST_TUCK) ~= "string" then',
            "local airRestTuck = tonumber(PickaxeCarry.AIR_REST_TUCK) or 0.016",
            "lift = lift - air * airRestTuck * carryWeight",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("bend = bend - air * airRestPitch * carryWeight"), feel.index("lift = lift - air * airRestTuck * carryWeight"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")


if __name__ == "__main__":
    unittest.main()
