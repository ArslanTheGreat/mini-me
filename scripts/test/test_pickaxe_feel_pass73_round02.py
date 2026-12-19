"""Pickaxe feel pass 73 round 02: idle grip side clearance (TEST ONLY)."""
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
class PickaxeFeelPass73Round02Test(unittest.TestCase):
    def test_round_02_idle_grip_side_clearance(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.REST_CLEAR_SIDE = 0.04", c)
        self.assertEqual(c.count("local clearSide = tonumber(PickaxeCarry.REST_CLEAR_SIDE) or 0.04"), 2)
        self.assertEqual(c.count("grip = grip + Vector3.new(clearSide, 0, 0)"), 2)
        self.assertEqual(c.count("local grip = torsoPos + gripBase + Vector3.new(shoulderSide, lift - dip, back - pull)"), 2)
        self.assertEqual(c.count("local gripRel = grip - (torsoPos + pivotBase)"), 1)
        self.assertEqual(c.count("local shoulderPos = torsoPos + pivot"), 1)
        for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
            self.assertEqual(a.read_bytes(), b.read_bytes())
if __name__ == "__main__":
    unittest.main()
