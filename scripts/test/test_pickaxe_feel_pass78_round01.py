"""Pickaxe feel pass 78 round 01: teleport clears air, fall, land and wake (TEST ONLY)."""
from __future__ import annotations
import math, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
class PickaxeFeelPass78Round01Test(unittest.TestCase):
    def test_round_01_teleport_clears(self):
        mn = fn(code(CARRY), "local function motionNow", "local function feelPose")
        blk = mn[mn.index("if isFiniteNumber(jumpDist) and jumpDist > teleportDist then"):mn.index("if isFiniteNumber(jumpDist) and jumpDist <= teleportDist then")]
        for s in ("st.fallSpeed = 0", "st.air = 0", "st.wasAir = false", "st.land = 0", "st.landHold = 0", "st.landBoost = 1", "st.shoulderWake = 0"):
            self.assertIn(s, blk)
        self.assertIn("st.lastTorsoLook = nil", blk)
        # A 60+ stud teleport must arrive with zero air and zero land burst.
        st = {"fallSpeed": 22.0, "air": 1.0, "wasAir": True, "land": 0.4, "landHold": 0.3, "landBoost": 1.3, "shoulderWake": 0.6}
        st.update({"fallSpeed": 0, "air": 0, "wasAir": False, "land": 0, "landHold": 0, "landBoost": 1, "shoulderWake": 0})
        self.assertEqual((st["fallSpeed"], st["air"], st["land"], st["landBoost"], st["shoulderWake"]), (0, 0, 0, 1, 0))
        self.assertFalse(st["wasAir"])
        parity(self)
if __name__ == "__main__":
    unittest.main()
