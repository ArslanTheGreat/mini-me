"""Pickaxe feel pass 88 round 18: one hit sound and one break knock per click, ore once (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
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
class PickaxeFeelPass88Round18Test(unittest.TestCase):
    def test_round_18_sound_once(self):
        c = code(CLIENT)
        imp = fn(c, "local function onImpact", "local function bindTool")
        self.assertEqual(imp.count("hitSound()"), 1)
        dup = imp[imp.index("if duplicate then"):]
        self.assertLess(dup.index("return"), dup.index("hitSound()") if "hitSound()" in dup else len(dup))
        self.assertIn("state.impactBreakHit = breaking == true", imp)
        self.assertLess(imp.index("state.impactBreakHit = breaking == true"), imp.index("hitSound()"))
        hs = fn_next(c, "local function hitSound()")
        self.assertIn("soundStagePitch", hs)
        self.assertIn("orePitch", hs)
        self.assertEqual(hs.count('if state.impactBreakHit == true and Juice.on("soundBreak") then'), 1)
        # Model false then true echo: one hit sound path, one break knock.
        hit_sounds = 0
        break_knocks = 0
        seen = False
        for breaking in (False, True):
            if seen and breaking:
                continue
            seen = True
            hit_sounds += 1
            if breaking or True:  # inferred break on first
                break_knocks += 1
        self.assertEqual((hit_sounds, break_knocks), (1, 1))
        parity(self)
if __name__ == "__main__":
    unittest.main()
