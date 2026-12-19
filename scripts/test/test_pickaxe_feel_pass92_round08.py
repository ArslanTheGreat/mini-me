"""Pickaxe feel pass 92 round 08: one hit sound per click and duplicate echo returns early (TEST ONLY)."""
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
class PickaxeFeelPass92Round08Test(unittest.TestCase):
    def test_round_08_one_per_click(self):
        c = code(CLIENT)
        imp = fn(c, "local function onImpact", "local function bindTool")
        self.assertEqual(c.count("	hitSound()"), 1)
        self.assertEqual(imp.count("	hitSound()"), 1)
        hs = fn_next(c, "local function hitSound()")
        self.assertIn("local hitSoundEpoch = soundEpoch", hs)
        dup = imp[imp.index("if duplicate then"):]
        self.assertLess(dup.index("return"), imp.index("hitSound()") - imp.index("local function onImpact"))
        self.assertIn("state.impactBreakHit = breaking == true", imp)
        self.assertLess(imp.index("state.impactBreakHit = breaking == true"), imp.index("hitSound()"))
        self.assertLess(imp.index("hitSound()"), imp.index("state.impactBreakHit = false"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
