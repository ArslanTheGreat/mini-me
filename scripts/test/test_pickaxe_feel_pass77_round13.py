"""Pickaxe feel pass 77 round 13: arc tilt follows the named swing direction (TEST ONLY)."""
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
class PickaxeFeelPass77Round13Test(unittest.TestCase):
    def test_round_13_tilt_follows_sweep(self):
        sl = fn(code(CLIENT), "local function slash", "local function sparks")
        self.assertIn("local tiltDeg = if stage == 2 then -25 elseif stage == 3 then 25 else 0", sl)
        a = sl.index("tiltDeg = tiltDeg + arcTilt")
        b = sl.index("tiltDeg = tiltDeg * Juice.hitStreakTilt(state.hitHeat)")
        blk = sl[a:b]
        self.assertIn('if swingKey == "left" and tiltDeg > 0 and sweep < 0 then', blk)
        self.assertIn("tiltDeg = -tiltDeg", blk)
        self.assertIn('elseif swingKey == "right" and tiltDeg < 0 and sweep > 0 then', blk)
        self.assertGreater(sl.index("local swingKey"), 0)
        self.assertLess(sl.index("local swingKey"), sl.index("local tiltDeg = if stage"))
        def align(key, sweep, tilt):
            if key == "left" and tilt > 0 and sweep < 0: tilt = -tilt
            elif key == "right" and tilt < 0 and sweep > 0: tilt = -tilt
            return tilt
        self.assertEqual(align("left", -1, 14), -14)
        self.assertEqual(align("right", 1, -14), 14)
        self.assertEqual(align("left", -1, -14), -14)
        self.assertEqual(align("right", 1, 14), 14)
        parity(self)
if __name__ == "__main__":
    unittest.main()
