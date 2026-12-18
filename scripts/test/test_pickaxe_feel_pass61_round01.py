"""Pickaxe feel pass 61 round 01: idle shoulder rest tilts the pick head slowly (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
CARRY_MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass61Round01Test(unittest.TestCase):
    def test_round_01_idle_rest_tilt(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_61 = 61", c)
        self.assertIn("PickaxeCarry.IDLE_REST_TILT = 0.006", c)
        self.assertIn("PickaxeCarry.IDLE_REST_TILT_RATE = 0.33", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.IDLE_REST_TILT) ~= "number" and type(PickaxeCarry.IDLE_REST_TILT) ~= "string" then',
            "local idleRestTilt = tonumber(PickaxeCarry.IDLE_REST_TILT) or 0.006",
            "local idleRestTiltRate = tonumber(PickaxeCarry.IDLE_REST_TILT_RATE) or 0.33",
            "headBack = headBack + math.sin(t * idleRestTiltRate) * idleRestTilt * carryWeight * driftCut",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("bend = bend + math.sin(t * idleRestPulseRate) * idleRestPulse * carryWeight * driftCut"), feel.index("headBack = headBack + math.sin(t * idleRestTiltRate) * idleRestTilt * carryWeight * driftCut"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")


if __name__ == "__main__":
    unittest.main()
