"""Pickaxe feel pass 57 round 04: jumping pitches the pick head back a touch through the air (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
CARRY_MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass57Round04Test(unittest.TestCase):
    def test_round_04_air_rest_pitch(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.AIR_REST_PITCH = 0.014", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.AIR_REST_PITCH) ~= "number" and type(PickaxeCarry.AIR_REST_PITCH) ~= "string" then',
            "local airRestPitch = tonumber(PickaxeCarry.AIR_REST_PITCH) or 0.014",
            "bend = bend - air * airRestPitch * carryWeight",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("headBack = headBack + air * airRestDrift * carryWeight"), feel.index("bend = bend - air * airRestPitch * carryWeight"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
