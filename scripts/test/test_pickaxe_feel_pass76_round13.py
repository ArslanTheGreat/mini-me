"""Pickaxe feel pass 76 round 13: rotated shoulder grip stays finite (TEST ONLY)."""
from __future__ import annotations
import math, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
class PickaxeFeelPass76Round13Test(unittest.TestCase):
    def test_round_13_grip_finite(self):
        sh = fn(code(CARRY), "local function carryShoulderC0", "local function dropStrayRightGrip")
        self.assertIn("local okRotGrip, rotGrip = finiteVector3(grip)", sh)
        self.assertIn("if not okRotGrip or not rotGrip then", sh)
        self.assertIn("grip = torsoPos + gripBase + Vector3.new(shoulderSide + clearSide, lift - dip + clearLift, back - pull)", sh)
        self.assertLess(sh.index("local okRotGrip, rotGrip = finiteVector3(grip)"), sh.index("local shoulderPos = torsoPos + pivot"))
        self.assertLess(sh.index("grip = torsoPos + gripBase + Vector3.new"), sh.index("local shoulderPos = torsoPos + pivot"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
