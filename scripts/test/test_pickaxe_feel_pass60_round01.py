"""Pickaxe feel pass 60 round 01: idle shoulder rest pulses a small roll (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
CARRY_MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass60Round01Test(unittest.TestCase):
    def test_round_01_idle_rest_pulse(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_60 = 60", c)
        self.assertIn("PickaxeCarry.IDLE_REST_PULSE = 0.004", c)
        self.assertIn("PickaxeCarry.IDLE_REST_PULSE_RATE = 0.46", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.IDLE_REST_PULSE) ~= "number" and type(PickaxeCarry.IDLE_REST_PULSE) ~= "string" then',
            "local idleRestPulse = tonumber(PickaxeCarry.IDLE_REST_PULSE) or 0.004",
            "local idleRestPulseRate = tonumber(PickaxeCarry.IDLE_REST_PULSE_RATE) or 0.46",
            "bend = bend + math.sin(t * idleRestPulseRate) * idleRestPulse * carryWeight * driftCut",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("back = back + math.sin(t * idleRestDriftRate) * idleRestDrift * carryWeight * driftCut"), feel.index("bend = bend + math.sin(t * idleRestPulseRate) * idleRestPulse * carryWeight * driftCut"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")


if __name__ == "__main__":
    unittest.main()
