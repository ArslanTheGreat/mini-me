"""Pickaxe feel pass 84 round 12: bare hand and late impact make no number (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
def server_points(pick, hits_before):
    p = int(pick)
    h = int(hits_before)
    points = 1
    if p >= 3:
        points = 2
    progression = 1 + ((max(1, min(p, 8)) - 1) // 2)
    h += progression
    if p >= 2 and h % 3 == 0:
        h += 1
        points = 2
    if p >= 2 and h % 2 == 0:
        h += 1
        points = 2
    return points
class PickaxeFeelPass84Round12Test(unittest.TestCase):
    def test_round_12_bare_hand(self):
        c = code(CLIENT)
        impact = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("if not state.tool then", impact)
        self.assertLess(impact.index("if not state.tool then"), impact.index("flash(at, colour)"))
        self.assertLess(impact.index("if not state.tool then"), impact.index("floatNumber(at, points, points >= 2)"))
        self.assertIn("state.tool.Parent ~= character", impact)
        self.assertLess(impact.index("state.tool.Parent ~= character"), impact.index("floatNumber(at, points, points >= 2)"))
        self.assertIn("local hitSeam = seamNear(at)", impact)
        self.assertLess(impact.index("local hitSeam = seamNear(at)"), impact.index("flash(at, colour)"))
        sl = fn(c, "local function swingSlash()", "local function impactStar")
        self.assertIn("if tierKeyInHand() == nil then", sl)
        self.assertLess(sl.index("if tierKeyInHand() == nil then"), sl.index("clearStaleTouch()"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
