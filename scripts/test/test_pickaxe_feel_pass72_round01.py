"""Pickaxe feel pass 72 round 01: idle shoulder grip and arm (TEST ONLY)."""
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
class PickaxeFeelPass72Round01Test(unittest.TestCase):
    def test_round_01_idle_grip(self) -> None:
        j = code(JUICE)
        c = code(CARRY)
        self.assertIn("PickaxeCarry.SHOULDER_GRIP = Vector3.new(1.42, 0.32, -0.58)", c)
        self.assertIn("PickaxeCarry.SHOULDER_ARM_LENGTH = 0.78", c)
        self.assertNotIn("Vector3.new(1.5, 0.5, -1.32)", c)
        self.assertIn("local gripBase = if okGrip and rawGrip then rawGrip else Vector3.new(1.42, 0.32, -0.58)", c)
        self.assertIn("local reach = tonumber(PickaxeCarry.SHOULDER_ARM_LENGTH) or 0.78", c)
        for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (CARRY, MAP/"Client/PickaxeCarry.luau")):
            self.assertEqual(a.read_bytes(), b.read_bytes())
if __name__ == "__main__":
    unittest.main()
