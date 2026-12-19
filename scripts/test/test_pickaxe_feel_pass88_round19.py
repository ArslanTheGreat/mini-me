"""Pickaxe feel pass 88 round 19: duplicate events return before any sound or cue (TEST ONLY)."""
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
class PickaxeFeelPass88Round19Test(unittest.TestCase):
    def test_round_19_echo_quiet(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        dup = imp.index("if duplicate then")
        for later in ("flash(at, colour)", "hitSound()", "floatNumber(at, points, points >= 2)", 'runFx("impact crack", impactCrack, at, colour, oreHit)', 'runFx("impact ring", impactRing, at, colour, oreHit)', "state.impactStage = stageNow"):
            self.assertLess(dup, imp.index(later), later)
        self.assertIn("lastBreakShown = true", imp)
        self.assertIn("stageNow", imp)
        parity(self)
if __name__ == "__main__":
    unittest.main()
