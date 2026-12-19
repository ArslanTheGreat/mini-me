"""Pickaxe feel pass 94 round 01: carry marker (TEST ONLY)."""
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
RIDE = MAP / "Server/Ride.luau"
RIDECLIENT = MAP / "Client/RideClient.luau"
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
class PickaxeFeelPass94Round01Test(unittest.TestCase):
    def test_round_01_carry_marker(self):
        c = code(CARRY)
        r = raw(CARRY)
        self.assertIn("local FEEL_PASS_94 = 94", c)
        self.assertIn("PickaxeCarry.FEEL_PASS_94 = 94", c)
        self.assertIn("local FEEL_PASS_93 = 93", c)
        p = fn(r, '[Carry] feel pass 93 ready:', 'return PickaxeCarry')
        i93 = r.index('[Carry] feel pass 93 ready:')
        i94 = r.index('[Carry] feel pass 94 ready:')
        self.assertLess(i93, i94)
        line = r[i94:i94 + 420]
        for bit in ("HG_Riding", "HG_Ride", "non-empty id", "skates", "bike", "reli_bike", "respawn", "no ride attribute is written"):
            self.assertIn(bit, line)
        parity(self)
if __name__ == "__main__":
    unittest.main()
