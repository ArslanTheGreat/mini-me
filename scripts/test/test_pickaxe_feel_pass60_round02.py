"""Pickaxe feel pass 60 round 02: walking pushes the pick shaft slightly forward and back with each step (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
CARRY_MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass60Round02Test(unittest.TestCase):
    def test_round_02_walk_rest_push(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_60 = 60", c)
        self.assertIn("PickaxeCarry.WALK_REST_PUSH = 0.005", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.WALK_REST_PUSH) ~= "number" and type(PickaxeCarry.WALK_REST_PUSH) ~= "string" then',
            "local walkRestPush = tonumber(PickaxeCarry.WALK_REST_PUSH) or 0.005",
            "back = back - walkWave * walkRestPush * pace * carryWeight",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("lift = lift + math.max(0, walkWave) * walkRestLift * pace * carryWeight"), feel.index("back = back - walkWave * walkRestPush * pace * carryWeight"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")


if __name__ == "__main__":
    unittest.main()
