"""Pickaxe feel pass 61 round 04: jumping shifts the shaft slightly back through the air (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
CARRY_MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass61Round04Test(unittest.TestCase):
    def test_round_04_air_rest_back(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_61 = 61", c)
        self.assertIn("PickaxeCarry.AIR_REST_BACK = 0.010", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.AIR_REST_BACK) ~= "number" and type(PickaxeCarry.AIR_REST_BACK) ~= "string" then',
            "local airRestBack = tonumber(PickaxeCarry.AIR_REST_BACK) or 0.010",
            "back = back - air * airRestBack * carryWeight",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("side = side - air * airRestSide * carryWeight"), feel.index("back = back - air * airRestBack * carryWeight"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")


if __name__ == "__main__":
    unittest.main()
