"""Pickaxe feel pass 85 round 17: seam breaking on the hit keeps the same stat points (TEST ONLY)."""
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
class PickaxeFeelPass85Round17Test(unittest.TestCase):
    def test_round_17_break_hit(self):
        c = code(CLIENT)
        impact = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("points = hitNumberPoints(pickNow(), hitsBefore, dealt)", impact)
        self.assertIn("if oreHit then", impact)
        self.assertIn("points = 1", impact)
        self.assertNotIn("needed", impact[impact.index("hitNumberPoints(pickNow(), hitsBefore, dealt)"):impact.index("floatNumber(at, points, points >= 2)")])
        def points_and_after(pick, hits_before, needed):
            h = int(hits_before)
            p = int(pick)
            points = 2 if p >= 3 else 1
            prog = 1 + ((max(1, min(p, 8)) - 1) // 2)
            h += prog
            if p >= 2 and h % 3 == 0:
                h += 1
                points = 2
            if p >= 2 and h % 2 == 0:
                h += 1
                points = 2
            return points, min(h, needed)
        # A seam with 3 needed breaks on pick 2 with hits_before 1 (hits goes 2 then 3 -> points 2) and clamp to 3.
        for pick in range(1, 9):
            for hits in range(0, 8):
                for needed in (1, 2, 3, 4, 5):
                    pts, after = points_and_after(pick, hits, needed)
                    self.assertEqual(pts, server_points(pick, hits, needed))
                    self.assertIn(pts, (1, 2))
                    self.assertLessEqual(after, needed)
                    self.assertGreaterEqual(after, 0)
        self.assertEqual(points_and_after(2, 1, 3), (2, 3))
        self.assertEqual(points_and_after(1, 0, 3), (1, 1))
        parity(self)
if __name__ == "__main__":
    unittest.main()
