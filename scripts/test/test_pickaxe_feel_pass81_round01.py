"""Pickaxe feel pass 81 round 01: pass 81 carry constants exist in order (TEST ONLY)."""
from __future__ import annotations
import re, unittest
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
class PickaxeFeelPass81Round01Test(unittest.TestCase):
    def test_round_01_carry_constant(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_81 = 81", c)
        self.assertIn('PickaxeCarry.SWING_RESET_ATTR = "HG_PickSwingReset"', c)
        self.assertLess(c.index("PickaxeCarry.FEEL_PASS_80 = 80"), c.index("PickaxeCarry.FEEL_PASS_81 = 81"))
        self.assertLess(c.index("PickaxeCarry.FEEL_PASS_81 = 81"), c.index('PickaxeCarry.SWING_RESET_ATTR = "HG_PickSwingReset"'))
        parity(self)
if __name__ == "__main__":
    unittest.main()
