"""Pickaxe feel pass 85 round 14: numberOrigin keeps numbers out of the hit bar band and above the hotbar (TEST ONLY)."""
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
class PickaxeFeelPass85Round14Test(unittest.TestCase):
    def test_round_14_safe_zones(self):
        c = code(CLIENT)
        self.assertIn("local NUMBER_TOP_CLEARANCE = 52", c)
        self.assertIn("local NUMBER_BAR_CLEARANCE = 26", c)
        self.assertIn("local NUMBER_HOTBAR_CLEARANCE = 96", c)
        no = fn(c, "local function numberOrigin(at: Vector3, serial: number, onPhone: boolean): Vector3", "local function floatNumber")
        self.assertIn("top = math.min(NUMBER_TOP_CLEARANCE, height * 0.25)", no)
        self.assertIn("bottom = math.max(top, height - math.min(NUMBER_HOTBAR_CLEARANCE, height * 0.28))", no)
        self.assertIn("local barHalf = math.min(NUMBER_BAR_CLEARANCE, height * 0.12)", no)
        self.assertIn("if math.abs(y - middle) < barHalf then", no)
        self.assertLess(no.index("camera:WorldToViewportPoint(origin)"), no.index("local barHalf"))
        self.assertLess(no.index("local barHalf"), no.index("camera:ViewportPointToRay(x, y)"))
        # Model safe Y: near centre pushed out, near bottom lifted above hotbar, near top pushed down.
        def safe(y, h=568):
            top = min(52, h * 0.25)
            bottom = max(top, h - min(96, h * 0.28))
            y = min(max(y, top), bottom)
            mid = h * 0.5
            half = min(26, h * 0.12)
            if abs(y - mid) < half:
                y = mid - half if y < mid else mid + half
                y = min(max(y, top), bottom)
            return y
        self.assertEqual(safe(10), 52)
        self.assertEqual(safe(560), 472)
        self.assertEqual(safe(284), 310)
        self.assertEqual(safe(270), 258)
        for y in (0, 50, 100, 270, 284, 300, 472, 560):
            v = safe(y)
            self.assertGreaterEqual(v, 52)
            self.assertLessEqual(v, 472)
            self.assertGreaterEqual(abs(v - 284), 26)
        parity(self)
if __name__ == "__main__":
    unittest.main()
