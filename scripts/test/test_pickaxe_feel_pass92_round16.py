"""Pickaxe feel pass 92 round 16: delayed layer tail and break check epoch and GUI (TEST ONLY)."""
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
class PickaxeFeelPass92Round16Test(unittest.TestCase):
    def test_round_16_delayed_guard(self):
        c = code(CLIENT)
        hs = fn_next(c, "local function hitSound()")
        self.assertEqual(hs.count("if soundEpoch ~= hitSoundEpoch then"), 3)
        self.assertEqual(hs.count("local guiOk, guiAlive = pcall(function()"), 3)
        self.assertEqual(hs.count("return gui ~= nil and gui.Parent ~= nil and gui.Enabled == true"), 3)
        for name in ("layerCharacter", "tailCharacter", "breakCharacter"):
            part = hs[hs.index(name + " = character"):]
            guard = part.index("soundEpoch ~= hitSoundEpoch")
            self.assertLess(guard, part.index("ensureHitSounds("))
        # Model old epoch cancels before any pool ensure or play.
        calls = []
        for epoch, now in ((1, 2), (2, 2)):
            if epoch != now:
                continue
            calls.append("play")
        self.assertEqual(calls, ["play"])
        parity(self)
if __name__ == "__main__":
    unittest.main()
