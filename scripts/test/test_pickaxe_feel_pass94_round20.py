"""Pickaxe feel pass 94 round 20: scope and untouched files (TEST ONLY)."""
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
class PickaxeFeelPass94Round20Test(unittest.TestCase):
    def test_round_20_scope(self):
        c = code(CARRY)
        j = code(CLIENT)
        r = raw(RIDE)
        rc = raw(RIDECLIENT)
        self.assertEqual(j.count("SetAttribute"), 0)
        self.assertNotIn('SetAttribute("HG_Ride"', c)
        self.assertNotIn('SetAttribute("HG_Ride"', j)
        self.assertNotIn('SetAttribute("HG_Riding"', c)
        self.assertNotIn('SetAttribute("HG_Riding"', j)
        self.assertIn('player:SetAttribute("HG_Ride", id)', r)
        self.assertIn('player:SetAttribute("HG_Ride", nil)', r)
        self.assertIn('GetAttributeChangedSignal("HG_Ride")', rc)
        self.assertIn("PickaxeCarry.FEEL_PASS_94 = 94", c)
        self.assertIn("local FEEL_PASS_94 = 94", j)
        # Protected files and ride files carry no pass 94 marker.
        for path in (JUICE, SERVER, RIDE, RIDECLIENT, HOVER):
            self.assertNotIn("FEEL_PASS_94", raw(path), path.name)
        self.assertIn('player:GetAttribute("HG_Ride")', c)
        self.assertIn('player:GetAttribute("HG_Ride")', j)
        parity(self)
if __name__ == "__main__":
    unittest.main()
