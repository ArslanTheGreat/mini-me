"""Pickaxe feel pass 59 round 05: landing shifts the pick back a little as the body absorbs the fall (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
CARRY_MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass59Round05Test(unittest.TestCase):
    def test_round_05_land_rest_back(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_59 = 59", c)
        self.assertIn("PickaxeCarry.LAND_REST_BACK = 0.007", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.LAND_REST_BACK) ~= "number" and type(PickaxeCarry.LAND_REST_BACK) ~= "string" then',
            "local landRestBack = tonumber(PickaxeCarry.LAND_REST_BACK) or 0.007",
            "back = back - math.sin(land * math.pi) * landRestBack * carryWeight",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("headLift = headLift + math.sin(land * math.pi) * landRestTip * carryWeight"), feel.index("back = back - math.sin(land * math.pi) * landRestBack * carryWeight"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")


if __name__ == "__main__":
    unittest.main()
