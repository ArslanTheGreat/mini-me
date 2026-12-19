"""Pickaxe feel pass 94 round 19: other ride attributes reported (TEST ONLY)."""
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
class PickaxeFeelPass94Round19Test(unittest.TestCase):
    def test_round_19_other_attrs(self):
        c = code(CARRY)
        j = code(CLIENT)
        r = raw(RIDE)
        self.assertIn("PickaxeCarry.FEEL_PASS_94 = 94", c)
        self.assertIn("local FEEL_PASS_94 = 94", j)
        # Only HG_Riding and HG_Ride are ride state; glide, speed, reason, blocked and focus are not ride booleans for carry.
        for attr in ("HG_Gliding", "HG_RideSpeed", "HG_RideWhy", "HG_RideBlocked", "HG_Focus", "HG_FocusItem"):
            self.assertNotIn(attr, c)
            self.assertNotIn(attr, j)
        self.assertNotIn("BETA_RideHipBase", c)
        self.assertNotIn("BETA_RideHipBase", j)
        self.assertIn('player:SetAttribute("HG_Gliding", true)', r)
        self.assertIn('player:SetAttribute("HG_RideBlocked", not ok)', r)
        self.assertIn('hum:SetAttribute("BETA_RideHipBase", base)', r)
        self.assertNotIn("Seat", r)
        report = MAP / "docs-pass94-report.txt"
        self.assertFalse(report.exists())
        parity(self)
if __name__ == "__main__":
    unittest.main()
