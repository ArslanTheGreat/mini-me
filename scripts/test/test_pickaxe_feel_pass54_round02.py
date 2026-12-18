"""Pickaxe feel pass 54 round 02: walk counter-sway holds the pick on the shoulder (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass54Round02Test(unittest.TestCase):
    def test_round_02_walk_rest_counter_sway(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.WALK_REST_SWAY = 0.014", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.WALK_REST_SWAY) ~= "number" and type(PickaxeCarry.WALK_REST_SWAY) ~= "string" then',
            "PickaxeCarry.WALK_REST_SWAY = nil",
            "local walkRestSway = tonumber(PickaxeCarry.WALK_REST_SWAY) or 0.014",
            "side = side - walkWave * walkRestSway * pace * carryWeight",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("side = side + idleDrift * carryWeight * driftCut"), feel.index("side = side - walkWave * walkRestSway * pace * carryWeight"))
        self.assertEqual(CARRY.read_bytes(), MAP.read_bytes(), "BETA and map PickaxeCarry must match")


if __name__ == "__main__":
    unittest.main()
