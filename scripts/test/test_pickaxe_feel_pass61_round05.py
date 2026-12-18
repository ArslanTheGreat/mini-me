"""Pickaxe feel pass 61 round 05: landing shifts the pick head slightly to the side with the settle (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
CARRY_MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass61Round05Test(unittest.TestCase):
    def test_round_05_land_rest_side(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_61 = 61", c)
        self.assertIn("PickaxeCarry.LAND_REST_SIDE = 0.008", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.LAND_REST_SIDE) ~= "number" and type(PickaxeCarry.LAND_REST_SIDE) ~= "string" then',
            "local landRestSide = tonumber(PickaxeCarry.LAND_REST_SIDE) or 0.008",
            "side = side + math.sin(land * math.pi) * landRestSide * carryWeight",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("headBack = headBack + math.sin(land * math.pi) * landRestHead * carryWeight"), feel.index("side = side + math.sin(land * math.pi) * landRestSide * carryWeight"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")


if __name__ == "__main__":
    unittest.main()
