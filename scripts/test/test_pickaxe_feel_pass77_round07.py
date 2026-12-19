"""Pickaxe feel pass 77 round 07: re-equip starts with clean swing fields (TEST ONLY)."""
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
class PickaxeFeelPass77Round07Test(unittest.TestCase):
    def test_round_07_attach_fields(self):
        at = fn(code(CARRY), "function PickaxeCarry.attach(", "function PickaxeCarry.detach(")
        self.assertIn("wasSwinging = false,", at)
        self.assertIn("shoulderWake = 0,", at)
        self.assertLess(at.index("returnHold = 0,"), at.index("wasSwinging = false,"))
        self.assertLess(at.index("wasSwinging = false,"), at.index("shoulderWake = 0,"))
        self.assertLess(at.index("shoulderWake = 0,"), at.index("state = st"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
