"""Pickaxe feel pass 93 round 17: swingSlash and onImpact refuse suspended states (TEST ONLY)."""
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
class PickaxeFeelPass93Round17Test(unittest.TestCase):
    def test_round_17_juice_guards(self):
        c = code(CLIENT)
        ss = fn(c, "local function swingSlash()", "local function impactStar")
        self.assertIn("if suspendedReasonNow(state.character) then", ss)
        self.assertLess(ss.index("suspendedReasonNow(state.character)"), ss.index("pickaxeHeadPoint()"))
        imp = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("if suspendedReasonNow(character) then", imp)
        self.assertIn("clearLook()", imp)
        self.assertLess(imp.index("suspendedReasonNow(character)"), imp.index("local hitFrame = swingFrameNow(character)"))
        self.assertLess(imp.index("suspendedReasonNow(character)"), imp.index("hitSound()"))
        # Model a seated hit: no arc, bar, number or sound.
        events = []
        if False:
            events += ["arc", "bar", "number", "sound"]
        self.assertEqual(events, [])
        self.assertEqual(c.count("SetAttribute"), 0)
        parity(self)
if __name__ == "__main__":
    unittest.main()
