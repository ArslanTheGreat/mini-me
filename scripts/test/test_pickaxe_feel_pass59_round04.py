"""Pickaxe feel pass 59 round 04: jumping tips the pick head a little forward through the air (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
CARRY_MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass59Round04Test(unittest.TestCase):
    def test_round_04_air_rest_tip(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_59 = 59", c)
        self.assertIn("PickaxeCarry.AIR_REST_TIP = 0.012", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.AIR_REST_TIP) ~= "number" and type(PickaxeCarry.AIR_REST_TIP) ~= "string" then',
            "local airRestTip = tonumber(PickaxeCarry.AIR_REST_TIP) or 0.012",
            "headBack = headBack - air * airRestTip * carryWeight",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("lift = lift - air * airRestTuck * carryWeight"), feel.index("headBack = headBack - air * airRestTip * carryWeight"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")


if __name__ == "__main__":
    unittest.main()
