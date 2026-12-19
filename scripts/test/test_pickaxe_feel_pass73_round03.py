"""Pickaxe feel pass 73 round 03: idle grip lift clearance (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
class PickaxeFeelPass73Round03Test(unittest.TestCase):
    def test_round_03_idle_grip_lift_clearance(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.REST_CLEAR_LIFT = 0.03", c)
        self.assertEqual(c.count("local clearLift = tonumber(PickaxeCarry.REST_CLEAR_LIFT) or 0.03"), 2)
        self.assertEqual(c.count("grip = grip + Vector3.new(0, clearLift, 0)"), 2)
        first = c.index("grip = grip + Vector3.new(0, clearLift, 0)")
        second = c.index("grip = grip + Vector3.new(0, clearLift, 0)", first + 1)
        self.assertLess(c.index("local gripRel = grip", first), second)
        for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
            self.assertEqual(a.read_bytes(), b.read_bytes())
if __name__ == "__main__":
    unittest.main()
