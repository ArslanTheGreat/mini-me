"""Pickaxe feel pass 77 round 10: pass 77 constants and ready print (TEST ONLY)."""
from __future__ import annotations
import math, re, unittest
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
class PickaxeFeelPass77Round10Test(unittest.TestCase):
    def test_round_10_ready(self):
        c = code(CARRY)
        raw = CARRY.read_text(encoding="utf-8")
        self.assertIn("PickaxeCarry.FEEL_PASS_77 = 77", c)
        self.assertIn("[Carry] feel pass 77 ready:", raw)
        self.assertIn("[Carry] feel pass 76 ready:", raw)
        self.assertLess(raw.index("[Carry] feel pass 76 ready:"), raw.index("[Carry] feel pass 77 ready:"))
        self.assertIn("PickaxeCarry.FEEL_PASS_76 = 76", c)
        self.assertIn("PickaxeCarry.FEEL_PASS_75 = 75", c)
        parity(self)
if __name__ == "__main__":
    unittest.main()
