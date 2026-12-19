"""Pickaxe feel pass 79 round 20: pass 79 scope, untouched shared juice and R6 (TEST ONLY)."""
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
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
class PickaxeFeelPass79Round20Test(unittest.TestCase):
    def test_round_20_scope(self):
        c = code(CARRY); cl = code(CLIENT); j = code(JUICE)
        for src in (c, cl, j):
            self.assertNotIn(".Transform", src)
            self.assertNotIn("R15", src)
        self.assertNotIn("pass 79", j)
        self.assertNotIn("Destroying", j)
        self.assertIn("PickaxeCarry.FEEL_PASS_79 = 79", c)
        self.assertIn("PickaxeCarry.FEEL_PASS_78 = 78", c)
        self.assertIn("local function watchDestroy(tool)", cl)
        self.assertIn("clearAttributes(nil, child)", c)
        for key in ("slashLingerCap = 1.10", "slashCleanupPad = 0.05", "impactBarCleanupPad = 0.03"):
            self.assertIn(key, j)
        raw = JUICE.read_bytes()
        self.assertEqual(len(raw), 39766)
        parity(self)
if __name__ == "__main__":
    unittest.main()
