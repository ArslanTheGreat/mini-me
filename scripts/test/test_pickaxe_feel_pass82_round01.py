"""Pickaxe feel pass 82 round 01: pass 82 carry phone constants follow pass 81 (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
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
class PickaxeFeelPass82Round01Test(unittest.TestCase):
    def test_round_01_carry_constant(self):
        c = code(CARRY)
        for line in ('PickaxeCarry.FEEL_PASS_82 = 82', 'PickaxeCarry.PHONE_ATTR = "HG_PickCarryPhone"', 'PickaxeCarry.PHONE_REST_SCALE = 0.86', 'PickaxeCarry.PHONE_VIEW_MIN = 480', 'PickaxeCarry.PHONE_VIEW_MAX = 900'):
            self.assertIn(line, c)
        self.assertLess(c.index('PickaxeCarry.FEEL_PASS_81 = 81'), c.index('PickaxeCarry.FEEL_PASS_82 = 82'))
        self.assertLess(c.index('PickaxeCarry.FEEL_PASS_82 = 82'), c.index('PickaxeCarry.PHONE_ATTR = "HG_PickCarryPhone"'))
        self.assertIn('local UserInputService = game:GetService("UserInputService")', c)
        parity(self)
if __name__ == "__main__":
    unittest.main()
