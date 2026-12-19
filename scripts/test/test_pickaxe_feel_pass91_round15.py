"""Pickaxe feel pass 91 round 15: carry pass 91 marker and ready print (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
SERVER = BETA / "server/PhysicalMining.luau"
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
class Pass91Round15(unittest.TestCase):
    def test_round_15(self):
        r = raw(CARRY)
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_91 = 91", c)
        self.assertLess(c.index("PickaxeCarry.FEEL_PASS_90 = 90"), c.index("PickaxeCarry.FEEL_PASS_91 = 91"))
        lines = [l for l in r.splitlines() if "[Carry] feel pass 91 ready:" in l]
        self.assertEqual(len(lines), 1)
        self.assertLess(r.index("[Carry] feel pass 90 ready:"), r.index("[Carry] feel pass 91 ready:"))
        self.assertIn("clean-up pass", lines[0])
if __name__ == "__main__":
    unittest.main()
