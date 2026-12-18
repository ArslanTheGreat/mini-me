"""Pickaxe feel pass 59 round 01: idle shoulder rest drifts slowly forward and back (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
CARRY_MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass59Round01Test(unittest.TestCase):
    def test_round_01_idle_rest_drift(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_59 = 59", c)
        self.assertIn("PickaxeCarry.IDLE_REST_DRIFT = 0.005", c)
        self.assertIn("PickaxeCarry.IDLE_REST_DRIFT_RATE = 0.28", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.IDLE_REST_DRIFT) ~= "number" and type(PickaxeCarry.IDLE_REST_DRIFT) ~= "string" then',
            "local idleRestDrift = tonumber(PickaxeCarry.IDLE_REST_DRIFT) or 0.005",
            "local idleRestDriftRate = tonumber(PickaxeCarry.IDLE_REST_DRIFT_RATE) or 0.28",
            "back = back + math.sin(t * idleRestDriftRate) * idleRestDrift * carryWeight * driftCut",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("lift = lift + math.sin(t * idleRestBreatheRate) * idleRestBreathe * carryWeight * driftCut"), feel.index("back = back + math.sin(t * idleRestDriftRate) * idleRestDrift * carryWeight * driftCut"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")


if __name__ == "__main__":
    unittest.main()
