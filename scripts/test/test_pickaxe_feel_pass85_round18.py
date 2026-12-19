"""Pickaxe feel pass 85 round 18: an ore hit always shows 1 even with a stale seam LastHitPoints (TEST ONLY)."""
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
def server_points(pick, hits_before, needed=None):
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
    if needed is not None:
        h = min(h, needed)
    return points
class PickaxeFeelPass85Round18Test(unittest.TestCase):
    def test_round_18_ore_hit(self):
        c = code(CLIENT)
        impact = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("if oreHit then", impact)
        self.assertIn("points = 1", impact[impact.index("points = hitNumberPoints(pickNow(), hitsBefore, dealt)"):impact.index("floatNumber(at, points, points >= 2)")])
        self.assertLess(impact.index("points = hitNumberPoints(pickNow(), hitsBefore, dealt)"), impact.index("if oreHit then"))
        self.assertLess(impact.index("if oreHit then"), impact.index("floatNumber(at, points, points >= 2)"))
        self.assertIn('local oreHit = _tier == "ore"', impact)
        def ore_points(tier, stale_dealt=2, hits=None):
            points = 1 if tier == "ore" else server_points(2, hits or 0)
            if tier == "ore":
                points = 1
            return points
        self.assertEqual(ore_points("ore", 2, None), 1)
        self.assertEqual(ore_points("ore", 2, 3), 1)
        self.assertEqual(ore_points("wood", 2, 1), 2)
        parity(self)
if __name__ == "__main__":
    unittest.main()
