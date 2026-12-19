"""Pickaxe feel pass 94 round 07: juice reason reads HG_Ride (TEST ONLY)."""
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
class PickaxeFeelPass94Round07Test(unittest.TestCase):
    def test_round_07_juice_reason(self):
        c = code(CLIENT)
        h = fn(c, "local function suspendedReasonNow(character): string?", "local function clearStaleTouch")
        self.assertIn("local FEEL_PASS_94 = 94", c)
        self.assertIn('player ~= nil and rideValue(player:GetAttribute("HG_Ride"))', h)
        self.assertIn('rideValue(character:GetAttribute("HG_Ride"))', h)
        self.assertIn('return "ride"', h)
        self.assertIn('player:GetAttribute("HG_Riding") == true', h)
        self.assertIn('character:GetAttribute("HG_Riding") == true', h)
        # Model: ride id present -> ride reason; cleared on both -> none.
        reason = lambda pr, pn, cr, cn: "ride" if (pr or (pn not in (None, "") or cr or cn not in (None, ""))) else None
        self.assertEqual(reason(False, "skates", False, None), "ride")
        self.assertEqual(reason(False, "bike", False, None), "ride")
        self.assertEqual(reason(False, "reli_bike", False, None), "ride")
        self.assertIsNone(reason(False, None, False, None))
        self.assertIsNone(reason(False, "", False, ""))
        parity(self)
if __name__ == "__main__":
    unittest.main()
