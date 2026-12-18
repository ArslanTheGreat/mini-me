"""Pickaxe feel pass 56 round 05: landing rolls the pick head back through settle (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
CARRY_MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JUICE_MAP = ROOT / "projects/hidden-gems/Shared/PickaxeJuice.luau"
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
CLIENT_MAP = ROOT / "projects/hidden-gems/Client/PickaxeJuiceClient.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass56Round05Test(unittest.TestCase):
    def test_round_05_land_rest_rebound(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.LAND_REST_REBOUND = 0.010", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.LAND_REST_REBOUND) ~= "number" and type(PickaxeCarry.LAND_REST_REBOUND) ~= "string" then',
            "local landRestRebound = tonumber(PickaxeCarry.LAND_REST_REBOUND) or 0.010",
            "bend = bend + math.sin(land * math.pi) * landRestRebound * carryWeight",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("lift = lift - math.sin(land * math.pi) * landRestDip * carryWeight"), feel.index("bend = bend + math.sin(land * math.pi) * landRestRebound * carryWeight"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes(), "BETA and map PickaxeJuice must match")
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes(), "BETA and map PickaxeJuiceClient must match")


if __name__ == "__main__":
    unittest.main()
