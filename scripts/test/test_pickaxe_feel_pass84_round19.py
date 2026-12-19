"""Pickaxe feel pass 84 round 19: hit number placement stays inside a 320 px wide screen (TEST ONLY)."""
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
class PickaxeFeelPass84Round19Test(unittest.TestCase):
    def test_round_19_screen_placement(self):
        c = code(CLIENT)
        no = fn(c, "local function numberOrigin(at: Vector3, serial: number, onPhone: boolean): Vector3", "local function floatNumber")
        self.assertIn("local NUMBER_SCREEN_MARGIN = 24", c)
        self.assertIn("local margin = if onPhone then NUMBER_SCREEN_MARGIN else NUMBER_SCREEN_MARGIN / 2", no)
        self.assertIn("camera:WorldToViewportPoint(origin)", no)
        self.assertIn("local x = math.clamp(point.X, margin, maxX)", no)
        self.assertIn("local y = math.clamp(point.Y, margin, maxY)", no)
        self.assertIn("camera:ViewportPointToRay(x, y)", no)
        self.assertLess(no.index("camera:WorldToViewportPoint(origin)"), no.index("camera:ViewportPointToRay(x, y)"))
        def clamp_xy(x, y, w, h, phone):
            margin = 24 if phone else 12
            return min(max(x, margin), max(margin, w - margin)), min(max(y, margin), max(margin, h - margin))
        for x, y in ((-20, 10), (330, 700), (160, 300), (319, 100)):
            cx, cy = clamp_xy(x, y, 320, 568, True)
            self.assertGreaterEqual(cx, 24)
            self.assertLessEqual(cx, 296)
            self.assertGreaterEqual(cy, 24)
            self.assertLessEqual(cy, 544)
        cx, cy = clamp_xy(160, 300, 320, 568, True)
        self.assertEqual((cx, cy), (160, 300))
        cx, cy = clamp_xy(-20, 10, 1920, 1080, False)
        self.assertEqual((cx, cy), (12, 12))
        parity(self)
if __name__ == "__main__":
    unittest.main()
