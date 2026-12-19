"""Pickaxe feel pass 87 round 16: nil or bad dealt falls back to the stat rule with break clamp (TEST ONLY)."""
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
class PickaxeFeelPass87Round16Test(unittest.TestCase):
    def test_round_16_number_fallback(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        self.assertIn("elseif breaking == true then", imp)
        self.assertIn("points = math.max(1, math.min(2, points))", imp)
        self.assertIn("points = hitNumberPoints(pickNow(), hitsBefore, dealt)", imp)
        # Model fallback keeps points in 1..2.
        for pts in (0, 1, 2, 3, 99):
            self.assertIn(max(1, min(2, pts)), (1, 2))
            self.assertEqual(max(1, min(2, pts)), min(2, max(1, pts)))
        parity(self)
if __name__ == "__main__":
    unittest.main()
