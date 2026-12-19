"""Pickaxe feel pass 87 round 07: breaking hit still draws bar, flash, arc and number with strong flags (TEST ONLY)."""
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
class PickaxeFeelPass87Round07Test(unittest.TestCase):
    def test_round_07_strong_look(self):
        c = code(CLIENT)
        imp = fn(c, "local function onImpact", "local function bindTool")
        for line in ("flash(at, colour)", 'runFx("impact star", impactStar, at, colour, oreHit)', 'runFx("impact crack", impactCrack, at, colour, oreHit)', 'runFx("impact ring", impactRing, at, colour, oreHit)', "state.impactBreaking = breaking == true", "local breakingHit = breaking == true", "state.impactBreakHit = breaking == true", "floatNumber(at, points, points >= 2)"):
            self.assertIn(line, imp)
        self.assertLess(imp.index("breaking = true"), imp.index('runFx("slash", slash, at, colour)'))
        self.assertLess(imp.index("breaking = true"), imp.index("floatNumber(at, points, points >= 2)"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
