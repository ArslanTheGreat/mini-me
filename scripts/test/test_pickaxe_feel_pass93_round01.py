"""Pickaxe feel pass 93 round 01: carry pass 93 marker and ready print (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
SERVER = BETA / "server/PhysicalMining.luau"
HOVER = BETA / "server/Hoverboard.luau"
def raw(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in raw(path).splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (SERVER, MAP/"Server/PhysicalMining.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
def fn_next(c, start):
    i = c.index(start)
    j = c.find(chr(10) + "local function ", i + 1)
    return c[i:j if j != -1 else len(c)]
class PickaxeFeelPass93Round01Test(unittest.TestCase):
    def test_round_01_carry_marker(self):
        r = raw(CARRY)
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_93 = 93", c)
        self.assertIn("local FEEL_PASS_93 = 93", c)
        line = [l for l in r.splitlines() if "[Carry] feel pass 93 ready:" in l]
        self.assertEqual(len(line), 1)
        p = line[0]
        for bit in ("seat", "hoverboard HG_Riding", "platform stand", "climb", "swim", "suspend the carry", "restore the arm and grip", "stray RightGrip", "mid-swing look", "dismount", "clamp to 0.1 s"):
            self.assertIn(bit, p)
        self.assertLess(r.index("[Carry] feel pass 91 ready:"), r.index("[Carry] feel pass 93 ready:"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
