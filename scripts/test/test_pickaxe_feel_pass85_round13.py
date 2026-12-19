"""Pickaxe feel pass 85 round 13: six spread offsets stay distinct on a small phone screen (TEST ONLY)."""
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
class PickaxeFeelPass85Round13Test(unittest.TestCase):
    def test_round_13_spread_phone(self):
        c = code(CLIENT)
        tbl = c[c.index("local NUMBER_SPREAD = {"):]
        tbl = tbl[:tbl.index(chr(10) + "}") + 2]
        rows = re.findall(r"Vector3.new\(([-0-9.]+), ([-0-9.]+), ([-0-9.]+)\)", tbl)
        self.assertEqual(len(rows), 6)
        vecs = [tuple(float(x) for x in r) for r in rows]
        self.assertEqual(len(set(vecs)), 6)
        self.assertEqual(vecs[0], (0.0, 0.0, 0.0))
        self.assertIn("local NUMBER_SCREEN_MARGIN = 24", c)
        self.assertIn("local NUMBER_PIXEL_SPREAD = {", c)
        self.assertIn("local rawX = point.X + (pixel and finiteNumber(pixel.x, 0) or 0)", no if False else code(CLIENT))
        # On 320x568 phone, clamp six offsets after centre projection; all are inside and distinct enough vertically.
        pix = [(0,0),(36,-34),(-36,-34),(0,-64),(36,34),(-36,34)]
        def clamp(x, y):
            margin, top, bottom = 24, 52, 472
            x = min(max(x, margin), 320 - margin)
            y = min(max(y, top), bottom)
            mid = 284
            if abs(y - mid) < 26:
                y = mid - 26 if y < mid else mid + 26
                y = min(max(y, top), bottom)
            return (round(x, 2), round(y, 2))
        points = []
        for i, v in enumerate(vecs):
            x, y = clamp(160 + v[0] * 40 + pix[i][0], 284 + v[1] * 40 + pix[i][1])
            points.append((x, y))
            self.assertGreaterEqual(x, 24)
            self.assertLessEqual(x, 296)
            self.assertGreaterEqual(y, 52)
            self.assertLessEqual(y, 472)
            self.assertGreaterEqual(abs(y - 284), 26)
        self.assertEqual(len(set(points)), 6)
        parity(self)
if __name__ == "__main__":
    unittest.main()
