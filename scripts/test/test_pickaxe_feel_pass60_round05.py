"""Pickaxe feel pass 60 round 05: landing rolls the pick head slightly with the settle (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
CARRY_MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass60Round05Test(unittest.TestCase):
    def test_round_05_land_rest_head(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_60 = 60", c)
        self.assertIn("PickaxeCarry.LAND_REST_HEAD = 0.006", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.LAND_REST_HEAD) ~= "number" and type(PickaxeCarry.LAND_REST_HEAD) ~= "string" then',
            "local landRestHead = tonumber(PickaxeCarry.LAND_REST_HEAD) or 0.006",
            "headBack = headBack + math.sin(land * math.pi) * landRestHead * carryWeight",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("back = back - math.sin(land * math.pi) * landRestBack * carryWeight"), feel.index("headBack = headBack + math.sin(land * math.pi) * landRestHead * carryWeight"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")


if __name__ == "__main__":
    unittest.main()
