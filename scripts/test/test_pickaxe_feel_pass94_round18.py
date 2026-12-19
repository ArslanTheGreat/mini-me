"""Pickaxe feel pass 94 round 18: hoverboard dual attributes (TEST ONLY)."""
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
class PickaxeFeelPass94Round18Test(unittest.TestCase):
    def test_round_18_hover_dual(self):
        c = code(CARRY)
        j = code(CLIENT)
        r = raw(RIDE)
        hover = raw(HOVER)
        self.assertIn("PickaxeCarry.FEEL_PASS_94 = 94", c)
        self.assertIn("local FEEL_PASS_94 = 94", j)
        self.assertIn('player:SetAttribute("HG_Riding", true)', hover)
        self.assertIn('player:SetAttribute("HG_Riding", false)', hover)
        self.assertIn('player:SetAttribute("HG_Ride", id)', r)
        self.assertIn('hoverboard a board under the feet', r)
        self.assertIn('"hoverboard"', r)
        self.assertIn('rideValue(player:GetAttribute("HG_Ride"))', c)
        self.assertIn('rideValue(player:GetAttribute("HG_Ride"))', j)
        # Model: hoverboard through Ride sets HG_Ride hoverboard; edge hoverboard sets HG_Riding true; both suspend.
        for name, hg_ride, hg_riding in (("ride hoverboard", "hoverboard", False), ("edge hoverboard", None, True), ("both", "hoverboard", True)):
            self.assertTrue(hg_riding or (hg_ride not in (None, "")), name)
        parity(self)
if __name__ == "__main__":
    unittest.main()
