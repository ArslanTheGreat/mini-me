"""Pickaxe feel pass 54 round 03: run stride bounces the shoulder rest (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass54Round03Test(unittest.TestCase):
    def test_round_03_run_rest_bob(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.RUN_REST_BOB = 0.020", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.RUN_REST_BOB) ~= "number" and type(PickaxeCarry.RUN_REST_BOB) ~= "string" then',
            "PickaxeCarry.RUN_REST_BOB = nil",
            "local runRestBob = tonumber(PickaxeCarry.RUN_REST_BOB) or 0.020",
            "lift = lift + math.abs(sprintWave) * runRestBob * run * carryWeight",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("local sprintWave = math.sin(t * sprintRate)"), feel.index("lift = lift + math.abs(sprintWave) * runRestBob * run * carryWeight"))
        self.assertEqual(CARRY.read_bytes(), MAP.read_bytes(), "BETA and map PickaxeCarry must match")


if __name__ == "__main__":
    unittest.main()
