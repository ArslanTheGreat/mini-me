"""Pickaxe feel pass 58 round 03: running tips the pick head back on each stride (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
CARRY_MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass58Round03Test(unittest.TestCase):
    def test_round_03_run_rest_tip(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_58 = 58", c)
        self.assertIn("PickaxeCarry.RUN_REST_TIP = 0.012", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.RUN_REST_TIP) ~= "number" and type(PickaxeCarry.RUN_REST_TIP) ~= "string" then',
            "local runRestTip = tonumber(PickaxeCarry.RUN_REST_TIP) or 0.012",
            "back = back + sprintWave * runRestTip * run * carryWeight",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("lift = lift - math.max(0, -sprintWave) * runRestCushion * run * carryWeight"), feel.index("back = back + sprintWave * runRestTip * run * carryWeight"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")


if __name__ == "__main__":
    unittest.main()
