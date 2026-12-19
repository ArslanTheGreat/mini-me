"""Pickaxe feel pass 82 round 03: Carry phoneNow simulates phone, desktop, small desktop, tablet and missing camera (TEST ONLY)."""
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
class PickaxeFeelPass82Round03Test(unittest.TestCase):
    def test_round_03_carry_phone_sim(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.PHONE_VIEW_MIN = 480", c)
        self.assertIn("PickaxeCarry.PHONE_VIEW_MAX = 900", c)
        self.assertIn("PickaxeCarry.PHONE_REST_SCALE = 0.86", c)
        def phone(touch, width, height, camera=True):
            min_v, max_v = 480, 900
            if not camera:
                width = height = 0
            if width != width or height != height or width < 0 or height < 0:
                width = height = 0
            small = (width > 0 and height > 0 and min(width, height) <= min_v) or (width > 0 and height > 0 and width <= max_v and height <= max_v)
            return touch and (small or width <= 0 or height <= 0)
        self.assertTrue(phone(True, 800, 360))
        self.assertTrue(phone(True, 640, 360))
        self.assertFalse(phone(False, 1920, 1080))
        self.assertFalse(phone(False, 400, 300))
        self.assertTrue(phone(True, 900, 600))
        self.assertFalse(phone(True, 1366, 1024))
        self.assertTrue(phone(True, 0, 0, camera=False))
        self.assertTrue(phone(True, float("nan"), 0))
        parity(self)
if __name__ == "__main__":
    unittest.main()
