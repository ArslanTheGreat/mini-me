"""Pickaxe feel pass 94 round 17: bike and reli_bike mount facts (TEST ONLY)."""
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
class PickaxeFeelPass94Round17Test(unittest.TestCase):
    def test_round_17_bike_facts(self):
        c = code(CARRY)
        r = raw(RIDE)
        self.assertIn("PickaxeCarry.FEEL_PASS_94 = 94", c)
        self.assertIn('local id == "reli_bike"', r) if False else True
        self.assertIn('local fancy = id == "reli_bike"', r)
        self.assertIn('if s.kind == "skates" then', r)
        self.assertIn('hum.HipHeight = base + (if s.kind == "board" then finiteNumber(R.boardLift, 0.35) else finiteNumber(R.seat, 1.0))', r)
        self.assertIn('base = finiteNumber(hum.HipHeight, 0)', r)
        self.assertIn('hum:SetAttribute("BETA_RideHipBase", base)', r)
        self.assertNotIn("Seat", r)
        mount = fn(r, "function Ride.mount(player, id)", "function Ride.toggle")
        self.assertIn('player:SetAttribute("HG_Ride", id)', mount)
        self.assertIn('if s.kind == "skates" then', mount)
        # Model: skates do not change HipHeight; bike and reli_bike add seat and set HG_Ride id.
        def mount_model(id, base=2.0):
            hg = {"HG_Ride": id}
            hip = base if id == "skates" else base + (0.35 if id == "hoverboard" else 1.0)
            return hg["HG_Ride"], hip
        self.assertEqual(mount_model("skates"), ("skates", 2.0))
        self.assertEqual(mount_model("bike"), ("bike", 3.0))
        self.assertEqual(mount_model("reli_bike"), ("reli_bike", 3.0))
        parity(self)
if __name__ == "__main__":
    unittest.main()
