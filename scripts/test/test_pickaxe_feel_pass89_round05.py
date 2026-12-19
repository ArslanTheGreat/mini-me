"""Pickaxe feel pass 89 round 05: a normal stage jump from 0 to 3 clamps to one stage ahead (TEST ONLY)."""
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
class PickaxeFeelPass89Round05Test(unittest.TestCase):
    def test_round_05_jump_clamp(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        seg = imp[imp.index("local stageNow = seamStageNow"):imp.index("local stagePrev = hitSeam")]
        self.assertIn("local spentNow = false", seg)
        self.assertIn('spentNow = hitSeam:GetAttribute("Spent") == true', seg)
        self.assertIn("local prevClamp = seamStageSeen[hitSeam]", seg)
        self.assertIn("if prevClamp ~= nil and breaking ~= true and not spentNow and stageNow > prevClamp + 1 then", seg)
        self.assertIn("stageNow = math.min(3, prevClamp + 1)", seg)
        def clamp(prev, now, breaking=False, spent=False):
            if prev is not None and not breaking and not spent and now > prev + 1:
                return min(3, prev + 1)
            return now
        self.assertEqual(clamp(0, 3), 1)
        self.assertEqual(clamp(1, 3), 2)
        self.assertEqual(clamp(2, 3), 3)
        self.assertEqual(clamp(0, 3, breaking=True), 3)
        self.assertEqual(clamp(0, 3, spent=True), 3)
        parity(self)
if __name__ == "__main__":
    unittest.main()
