"""Pickaxe feel pass 92 round 07: main hit sets id volume pitch before stop and play (TEST ONLY)."""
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
class PickaxeFeelPass92Round07Test(unittest.TestCase):
    def test_round_07_main_setup(self):
        c = code(CLIENT)
        hs = fn_next(c, "local function hitSound()")
        self.assertIn("sound.SoundId = soundIdNow()", hs)
        self.assertIn("sound.Volume = CONFIG.soundVolume * Juice.hitStreakVolume(state.hitHeat)", hs)
        self.assertIn("sound.PlaybackSpeed = soundPitch(Juice.pitch() * Juice.hitStreakPitch(state.hitHeat) * soundStagePitch * orePitch)", hs)
        self.assertLess(hs.index("sound.PlaybackSpeed = soundPitch"), hs.index("sound:Stop()"))
        self.assertLess(hs.index("sound:Stop()"), hs.index("sound.TimePosition = 0"))
        self.assertLess(hs.index("sound.TimePosition = 0"), hs.index("sound:Play()"))
        sid = fn(c, "local function soundIdNow()", "local function ensureHitSounds")
        self.assertIn('return "rbxassetid://6895079853"', sid)
        self.assertIn('type(id) ~= "string" or id == ""', sid)
        parity(self)
if __name__ == "__main__":
    unittest.main()
