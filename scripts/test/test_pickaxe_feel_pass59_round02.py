"""Pickaxe feel pass 59 round 02: walking lifts the pick head a little on each toe-off (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
CARRY_MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass59Round02Test(unittest.TestCase):
    def test_round_02_walk_rest_lift(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_59 = 59", c)
        self.assertIn("PickaxeCarry.WALK_REST_LIFT = 0.006", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.WALK_REST_LIFT) ~= "number" and type(PickaxeCarry.WALK_REST_LIFT) ~= "string" then',
            "local walkRestLift = tonumber(PickaxeCarry.WALK_REST_LIFT) or 0.006",
            "lift = lift + math.max(0, walkWave) * walkRestLift * pace * carryWeight",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("lift = lift - math.abs(walkWave) * walkRestDip * pace * carryWeight"), feel.index("lift = lift + math.max(0, walkWave) * walkRestLift * pace * carryWeight"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")


if __name__ == "__main__":
    unittest.main()
