"""Pickaxe feel pass 58 round 01: idle shoulder rest breathes slowly up and down (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
CARRY_MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass58Round01Test(unittest.TestCase):
    def test_round_01_idle_rest_breathe(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_58 = 58", c)
        self.assertIn("PickaxeCarry.IDLE_REST_BREATHE = 0.007", c)
        self.assertIn("PickaxeCarry.IDLE_REST_BREATHE_RATE = 0.72", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.IDLE_REST_BREATHE) ~= "number" and type(PickaxeCarry.IDLE_REST_BREATHE) ~= "string" then',
            "local idleRestBreathe = tonumber(PickaxeCarry.IDLE_REST_BREATHE) or 0.007",
            "local idleRestBreatheRate = tonumber(PickaxeCarry.IDLE_REST_BREATHE_RATE) or 0.72",
            "lift = lift + math.sin(t * idleRestBreatheRate) * idleRestBreathe * carryWeight * driftCut",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("side = side + math.cos(t * idleRestSwayRate) * idleRestSway * carryWeight * driftCut"), feel.index("lift = lift + math.sin(t * idleRestBreatheRate) * idleRestBreathe * carryWeight * driftCut"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")


if __name__ == "__main__":
    unittest.main()
