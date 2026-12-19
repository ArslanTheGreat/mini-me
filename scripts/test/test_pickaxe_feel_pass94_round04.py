"""Pickaxe feel pass 94 round 04: ridingNow both attrs (TEST ONLY)."""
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
class PickaxeFeelPass94Round04Test(unittest.TestCase):
    def test_round_04_riding_helper(self):
        c = code(CARRY)
        r = fn(c, "local function ridingNow(character): boolean", "local function suspendedFor")
        self.assertIn('PickaxeCarry.FEEL_PASS_94 = 94', c)
        self.assertIn('rideValue(player:GetAttribute("HG_Ride"))', r)
        self.assertIn('rideValue(character:GetAttribute("HG_Ride"))', r)
        self.assertIn('player:GetAttribute("HG_Riding") == true or rideValue', r)
        self.assertIn('character:GetAttribute("HG_Riding") == true or rideValue', r)
        # Model OR: riding when either attribute says so on either instance; false only when all four are off.
        def ride(pr, pn, cr, cn):
            return pr or (pn is not None and pn != "") or cr or (cn is not None and cn != "")
        self.assertTrue(ride(False, "skates", False, None))
        self.assertTrue(ride(False, None, False, "bike"))
        self.assertTrue(ride(True, None, False, None))
        self.assertFalse(ride(False, None, False, None))
        self.assertFalse(ride(False, "", False, ""))
        parity(self)
if __name__ == "__main__":
    unittest.main()
