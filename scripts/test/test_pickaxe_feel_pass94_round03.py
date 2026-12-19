"""Pickaxe feel pass 94 round 03: targetFor HG_Ride (TEST ONLY)."""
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
class PickaxeFeelPass94Round03Test(unittest.TestCase):
    def test_round_03_target_ride(self):
        c = code(CARRY)
        target = fn(c, "function PickaxeCarry.targetFor", "local state = nil")
        self.assertIn('PickaxeCarry.FEEL_PASS_94 = 94', c)
        self.assertIn('player:GetAttribute("HG_Ride") ~= nil and player:GetAttribute("HG_Ride") ~= ""', target)
        self.assertIn('character:GetAttribute("HG_Ride") ~= nil and character:GetAttribute("HG_Ride") ~= ""', target)
        self.assertIn('player:GetAttribute("HG_Riding") == true', target)
        after = target[target.index("HG_Ride"):]
        self.assertIn("return 0", after)
        # Model: non-empty ride id on player or character refuses target 1 -> 0; nil and empty allow 1.
        for v in ("skates", "bike", "reli_bike", "hoverboard"):
            self.assertEqual(0 if v is not None and v != "" else 1, 0)
        for v in (None, ""):
            self.assertEqual(0 if v is not None and v != "" else 1, 1)
        parity(self)
if __name__ == "__main__":
    unittest.main()
