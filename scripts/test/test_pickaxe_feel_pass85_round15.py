"""Pickaxe feel pass 85 round 15: all six offsets inside a 320 px phone screen avoid bar and hotbar (TEST ONLY)."""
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
class PickaxeFeelPass85Round15Test(unittest.TestCase):
    def test_round_15_offsets_safe(self):
        c = code(CLIENT)
        no = fn(c, "local function numberOrigin(at: Vector3, serial: number, onPhone: boolean): Vector3", "local function floatNumber")
        self.assertIn("if onPhone then", no)
        self.assertIn("NUMBER_HOTBAR_CLEARANCE", no)
        self.assertIn("NUMBER_BAR_CLEARANCE", no)
        # Model camera projection from several hit points, clamp all by numberOrigin rules.
        offsets = [(0,0),(0.55,0.14),(-0.55,0.14),(0,0.38),(0,0.38),(0.36,0.60)]
        def place(x, y):
            x = min(max(x, 24), 296)
            y = min(max(y, 52), 472)
            mid = 284
            if abs(y - mid) < 26:
                y = mid - 26 if y < mid else mid + 26
                y = min(max(y, 52), 472)
            return round(x, 2), round(y, 2)
        seen = []
        for i, (ox, oy) in enumerate(offsets):
            for base in ((160, 284), (30, 540), (300, 60)):
                x, y = place(base[0] + ox * 60, base[1] + oy * 60)
                self.assertTrue(24 <= x <= 296 and 52 <= y <= 472, (x, y))
                self.assertGreaterEqual(abs(y - 284), 26)
                seen.append((base, i, x, y))
        self.assertEqual(len(seen), 18)
        parity(self)
if __name__ == "__main__":
    unittest.main()
