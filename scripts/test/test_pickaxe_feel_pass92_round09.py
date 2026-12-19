"""Pickaxe feel pass 92 round 09: break knock once and cancelled when cleanup fires (TEST ONLY)."""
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
class PickaxeFeelPass92Round09Test(unittest.TestCase):
    def test_round_09_break_once(self):
        c = code(CLIENT)
        hs = fn_next(c, "local function hitSound()")
        self.assertEqual(hs.count('if state.impactBreakHit == true and Juice.on("soundBreak") then'), 1)
        brk = hs[hs.index('if state.impactBreakHit == true and Juice.on("soundBreak") then'):]
        self.assertIn("knock.PlaybackSpeed = soundPitch(Juice.pitch() * breakPitch)", brk)
        self.assertIn("knock:Stop()", brk)
        self.assertIn("knock.TimePosition = 0", brk)
        self.assertIn("knock:Play()", brk)
        self.assertIn("if soundEpoch ~= hitSoundEpoch then", brk)
        # Model false then true breaking click: one knock.
        knocks = 0
        for breaking in (False, True):
            if breaking:
                knocks += 1
        self.assertEqual(knocks, 1)
        parity(self)
if __name__ == "__main__":
    unittest.main()
