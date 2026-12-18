"""Pickaxe feel pass 58 round 02: walking dips the pick head on each foot plant (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
CARRY_MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass58Round02Test(unittest.TestCase):
    def test_round_02_walk_rest_dip(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_58 = 58", c)
        self.assertIn("PickaxeCarry.WALK_REST_DIP = 0.008", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.WALK_REST_DIP) ~= "number" and type(PickaxeCarry.WALK_REST_DIP) ~= "string" then',
            "local walkRestDip = tonumber(PickaxeCarry.WALK_REST_DIP) or 0.008",
            "lift = lift - math.abs(walkWave) * walkRestDip * pace * carryWeight",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("headBack = headBack + math.abs(walkWave) * walkRestRoll * pace * carryWeight"), feel.index("lift = lift - math.abs(walkWave) * walkRestDip * pace * carryWeight"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")


if __name__ == "__main__":
    unittest.main()
