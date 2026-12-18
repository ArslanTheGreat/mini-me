"""Pickaxe feel pass 57 round 05: landing adds a small second settle bounce (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
CARRY_MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass57Round05Test(unittest.TestCase):
    def test_round_05_land_rest_settle(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.LAND_REST_SETTLE = 0.010", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.LAND_REST_SETTLE) ~= "number" and type(PickaxeCarry.LAND_REST_SETTLE) ~= "string" then',
            "local landRestSettle = tonumber(PickaxeCarry.LAND_REST_SETTLE) or 0.010",
            "lift = lift + math.sin(land * math.pi * 2) * landRestSettle * carryWeight",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("bend = bend + math.sin(land * math.pi) * landRestRebound * carryWeight"), feel.index("lift = lift + math.sin(land * math.pi * 2) * landRestSettle * carryWeight"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
