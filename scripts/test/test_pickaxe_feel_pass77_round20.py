"""Pickaxe feel pass 77 round 20: pass 77 ready print, copies and untouched shared juice (TEST ONLY)."""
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
class PickaxeFeelPass77Round20Test(unittest.TestCase):
    def test_round_20_ready_and_scope(self):
        raw = CLIENT.read_text(encoding="utf-8")
        self.assertIn("[Juice] feel pass 77 ready:", raw)
        self.assertIn("[Juice] feel pass 73 ready:", raw)
        self.assertLess(raw.index("[Juice] feel pass 73 ready:"), raw.index("[Juice] feel pass 77 ready:"))
        c = code(CARRY)
        cl = code(CLIENT)
        j = code(JUICE)
        for src in (c, cl, j):
            self.assertNotIn(".Transform", src)
            self.assertNotIn("R15", src)
        self.assertNotIn("pass 77", j)
        self.assertIn("slashLingerCap = 1.10", j)
        self.assertIn("impactBarCleanupPad = 0.03", j)
        parity(self)
if __name__ == "__main__":
    unittest.main()
