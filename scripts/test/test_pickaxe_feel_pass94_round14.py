"""Pickaxe feel pass 94 round 14: switch rides no flicker (TEST ONLY)."""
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
class PickaxeFeelPass94Round14Test(unittest.TestCase):
    def test_round_14_switch_rides(self):
        c = code(CARRY)
        h = fn(c, "local function ridingNow(character): boolean", "local function suspendedFor")
        j = code(CLIENT)
        jh = fn(j, "local function suspendedReasonNow(character): string?", "local function clearStaleTouch")
        self.assertIn("PickaxeCarry.FEEL_PASS_94 = 94", c)
        self.assertIn("local FEEL_PASS_94 = 94", j)
        self.assertIn('player:GetAttribute("HG_Riding") == true or rideValue(player:GetAttribute("HG_Ride"))', h)
        self.assertIn('player:GetAttribute("HG_Riding") == true', jh)
        self.assertIn('rideValue(player:GetAttribute("HG_Ride"))', jh)
        # Model OR bridge: HG_Ride set then HG_Riding set keeps carry suspended throughout (no frame false).
        states = []
        hg_ride, hg_riding = None, False
        on = lambda: hg_riding or (hg_ride not in (None, ""))
        states.append(on()); hg_ride = "skates"; states.append(on()); hg_riding = True; states.append(on())
        self.assertEqual(states, [False, True, True])
        hg_ride = None; states.append(on())
        self.assertEqual(states[-1], True)
        # Reverse bridge: HG_Riding true then HG_Ride set stays suspended; clearing each in turn still suspended until both gone.
        rev = []
        hg_riding, hg_ride = False, None
        on = lambda: hg_riding or (hg_ride not in (None, ""))
        hg_riding = True; rev.append(on()); hg_ride = "bike"; rev.append(on())
        hg_riding = False; rev.append(on()); hg_ride = None; rev.append(on())
        self.assertEqual(rev, [True, True, True, False])
        parity(self)
if __name__ == "__main__":
    unittest.main()
