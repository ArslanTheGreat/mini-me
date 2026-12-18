"""Pickaxe feel pass 54 round 01: idle shoulder rest rolls gently (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass54Round01Test(unittest.TestCase):
    def test_round_01_idle_rest_roll(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_54 = 54", c)
        self.assertIn("PickaxeCarry.IDLE_REST_ROLL = 0.010", c)
        self.assertIn("PickaxeCarry.IDLE_REST_RATE = 0.9", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.IDLE_REST_ROLL) ~= "number" and type(PickaxeCarry.IDLE_REST_ROLL) ~= "string" then',
            "local idleRestRoll = tonumber(PickaxeCarry.IDLE_REST_ROLL) or 0.010",
            "local idleRestRate = tonumber(PickaxeCarry.IDLE_REST_RATE) or 0.9",
            "side = side + math.sin(t * idleRestRate) * idleRestRoll * carryWeight * driftCut",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("local driftCut = math.clamp(1 - (pace + run) * idleDriftMoveCut, 0.2, 1)"), feel.index("local idleRestRoll = tonumber(PickaxeCarry.IDLE_REST_ROLL) or 0.010"))
        self.assertLess(feel.index("side = side + math.sin(t * idleRestRate) * idleRestRoll * carryWeight * driftCut"), feel.index("side = side + strafeWave * strafeSway * carryWeight"))
        self.assertEqual(CARRY.read_bytes(), MAP.read_bytes(), "BETA and map PickaxeCarry must match")


if __name__ == "__main__":
    unittest.main()
