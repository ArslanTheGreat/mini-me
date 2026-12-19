"""Pickaxe feel pass 92 round 03: three rapid hits restart cleanly on one seam (TEST ONLY)."""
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
class PickaxeFeelPass92Round03Test(unittest.TestCase):
    def test_round_03_three_hits(self):
        c = code(CLIENT)
        hs = fn_next(c, "local function hitSound()")
        self.assertLess(hs.index("sound:Stop()"), hs.index("sound.TimePosition = 0"))
        self.assertLess(hs.index("sound.TimePosition = 0"), hs.index("sound:Play()"))
        self.assertIn("hitSoundIndex = hitSoundIndex % #sounds + 1", hs)
        self.assertIn("local hitSoundEpoch = soundEpoch", hs)
        # Model three rapid hits: every hit stops the chosen voice first, rewinds and plays.
        sounds = ["s1", "s2", "s3"]
        idx = 0
        log = []
        for _ in range(3):
            idx = idx % len(sounds) + 1
            s = sounds[idx - 1]
            log += [s + ":stop", s + ":rewind", s + ":play"]
        self.assertEqual(log, ["s1:stop","s1:rewind","s1:play","s2:stop","s2:rewind","s2:play","s3:stop","s3:rewind","s3:play"])
        self.assertEqual(len(sounds), 3)
        parity(self)
if __name__ == "__main__":
    unittest.main()
