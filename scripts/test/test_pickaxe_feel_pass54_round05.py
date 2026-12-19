"""Pickaxe feel pass 54 round 05: landing settles the shoulder rest (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass54Round05Test(unittest.TestCase):
    def test_round_05_land_rest_roll(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.LAND_REST_ROLL = 0.014", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.LAND_REST_ROLL) ~= "number" and type(PickaxeCarry.LAND_REST_ROLL) ~= "string" then',
            "PickaxeCarry.LAND_REST_ROLL = nil",
            "local landRestRoll = tonumber(PickaxeCarry.LAND_REST_ROLL) or 0.014",
            "side = side + math.sin(land * math.pi) * landRestRoll * carryWeight",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("side = side + land * strafe * landStrafeSway * carryWeight"), feel.index("side = side + math.sin(land * math.pi) * landRestRoll * carryWeight"))
        self.assertEqual(CARRY.read_bytes(), MAP.read_bytes(), "BETA and map PickaxeCarry must match")


if __name__ == "__main__":
    unittest.main()
