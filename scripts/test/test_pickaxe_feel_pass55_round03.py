"""Pickaxe feel pass 55 round 03: run counter-sways the shoulder rest (TEST ONLY)."""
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


class PickaxeFeelPass55Round03Test(unittest.TestCase):
    def test_round_03_run_rest_sway(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.RUN_REST_SWAY = 0.022", c)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        for s in (
            'if type(PickaxeCarry.RUN_REST_SWAY) ~= "number" and type(PickaxeCarry.RUN_REST_SWAY) ~= "string" then',
            "local runRestSway = tonumber(PickaxeCarry.RUN_REST_SWAY) or 0.022",
            "side = side - sprintWave * runRestSway * run * carryWeight",
        ):
            self.assertIn(s, feel)
        self.assertLess(feel.index("lift = lift + math.abs(sprintWave) * runRestBob * run * carryWeight"), feel.index("side = side - sprintWave * runRestSway * run * carryWeight"))
        self.assertLess(feel.index("side = side - sprintWave * runRestSway * run * carryWeight"), feel.index("if type(PickaxeCarry.AIR_REST_ROLL)"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes(), "BETA and map PickaxeJuice must match")
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes(), "BETA and map PickaxeJuiceClient must match")


if __name__ == "__main__":
    unittest.main()
