"""Pickaxe feel pass 78 round 20: pass 78 ready, copies, untouched shared juice and R6 (TEST ONLY)."""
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
class PickaxeFeelPass78Round20Test(unittest.TestCase):
    def test_round_20_ready_scope(self):
        craw = CARRY.read_text(encoding="utf-8")
        jraw = CLIENT.read_text(encoding="utf-8")
        self.assertIn("[Carry] feel pass 78 ready:", craw)
        self.assertIn("[Juice] feel pass 78 ready:", jraw)
        self.assertLess(jraw.index("[Juice] feel pass 77 ready:"), jraw.index("[Juice] feel pass 78 ready:"))
        c = code(CARRY); cl = code(CLIENT); j = code(JUICE)
        for src in (c, cl, j):
            self.assertNotIn(".Transform", src)
            self.assertNotIn("R15", src)
        self.assertNotIn("pass 78", j)
        for key in ("slashLingerCap = 1.10", "slashCleanupPad = 0.05", "impactBarCleanupPad = 0.03"):
            self.assertIn(key, j)
        for key in ("PickaxeCarry.FEEL_PASS_74 = 74", "PickaxeCarry.FEEL_PASS_75 = 75", "PickaxeCarry.FEEL_PASS_76 = 76", "PickaxeCarry.FEEL_PASS_77 = 77"):
            self.assertIn(key, c)
        self.assertIn("PickaxeCarry.REST_HEAD_MIN_UP = 0.86", c)
        self.assertIn("PickaxeCarry.SHOULDER_WAKE_SECONDS = 0.12", c)
        parity(self)
if __name__ == "__main__":
    unittest.main()
