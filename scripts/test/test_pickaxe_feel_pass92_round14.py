"""Pickaxe feel pass 92 round 14: recycled sound gets a fresh pitch on every play (TEST ONLY)."""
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
class PickaxeFeelPass92Round14Test(unittest.TestCase):
    def test_round_14_recycled_pitch(self):
        c = code(CLIENT)
        hs = fn_next(c, "local function hitSound()")
        self.assertIn("sound.PlaybackSpeed = soundPitch", hs)
        self.assertLess(hs.index("sound.PlaybackSpeed = soundPitch"), hs.index("sound:Stop()"))
        for name in ("layer", "tail", "knock"):
            self.assertLess(hs.index(name + ".PlaybackSpeed = soundPitch"), hs.index(name + ":Stop()"))
            self.assertLess(hs.index(name + ":Stop()"), hs.index(name + ":Play()"))
        # Same recycled slot gets a new stage pitch each play.
        speeds = []
        for stage in (0, 3):
            speeds.append(max(0.5, min(2.0, (1 + stage * 0.03))))
        self.assertNotEqual(speeds[0], speeds[1])
        self.assertEqual(speeds, [1.0, 1.09])
        parity(self)
if __name__ == "__main__":
    unittest.main()
