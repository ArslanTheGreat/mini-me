"""Pickaxe feel pass 59 round 03: running rolls the pick head a little on each push-off (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
CARRY_MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass59Round03Test(unittest.TestCase):
    def test_round_03_run_rest_roll(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_59 = 59", c)
        self.assertIn("PickaxeCarry.RUN_REST_ROLL = 0.012", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.RUN_REST_ROLL) ~= "number" and type(PickaxeCarry.RUN_REST_ROLL) ~= "string" then',
            "local runRestRoll = tonumber(PickaxeCarry.RUN_REST_ROLL) or 0.012",
            "side = side + math.max(0, sprintWave) * runRestRoll * run * carryWeight",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("back = back + sprintWave * runRestTip * run * carryWeight"), feel.index("side = side + math.max(0, sprintWave) * runRestRoll * run * carryWeight"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")


if __name__ == "__main__":
    unittest.main()
