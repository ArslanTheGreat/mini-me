"""Pickaxe feel pass 61 round 03: running nods the pick head down a touch on foot contact (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
CARRY_MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass61Round03Test(unittest.TestCase):
    def test_round_03_run_rest_nod(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_61 = 61", c)
        self.assertIn("PickaxeCarry.RUN_REST_NOD = 0.007", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.RUN_REST_NOD) ~= "number" and type(PickaxeCarry.RUN_REST_NOD) ~= "string" then',
            "local runRestNod = tonumber(PickaxeCarry.RUN_REST_NOD) or 0.007",
            "headLift = headLift - math.max(0, -sprintWave) * runRestNod * run * carryWeight",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("lift = lift + math.max(0, sprintWave) * runRestLift * run * carryWeight"), feel.index("headLift = headLift - math.max(0, -sprintWave) * runRestNod * run * carryWeight"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")


if __name__ == "__main__":
    unittest.main()
