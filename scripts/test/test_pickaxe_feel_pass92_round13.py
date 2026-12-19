"""Pickaxe feel pass 92 round 13: pitch valid range clamps zero negative NaN and over limit (TEST ONLY)."""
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
class PickaxeFeelPass92Round13Test(unittest.TestCase):
    def test_round_13_pitch_clamp(self):
        c = code(CLIENT)
        self.assertIn("local SOUND_PITCH_MIN = 0.5", c)
        self.assertIn("local SOUND_PITCH_MAX = 2.0", c)
        sp = fn(c, "local function soundPitch(value: number): number", "local function soundIdNow")
        self.assertIn("return math.clamp(finiteNumber(value, 1), SOUND_PITCH_MIN, SOUND_PITCH_MAX)", sp)
        self.assertEqual(c.count("= soundPitch(Juice.pitch()"), 4)
        def clamp(v):
            if v != v or abs(v) == float("inf"):
                v = 1.0
            return max(0.5, min(2.0, v))
        for bad in (0.0, -3.0, float("nan"), 99.0, -0.0):
            self.assertGreaterEqual(clamp(bad), 0.5)
            self.assertLessEqual(clamp(bad), 2.0)
        self.assertLessEqual(clamp(1.36 * 1.1), 2.0)
        parity(self)
if __name__ == "__main__":
    unittest.main()
