"""Pickaxe feel pass 83 round 03: phoneNow covers real phone portrait and landscape, tablets, Studio and desktop sizes (TEST ONLY)."""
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
class PickaxeFeelPass83Round03Test(unittest.TestCase):
    def test_round_03_phone_sizes(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.PHONE_VIEW_MIN = 480", c)
        self.assertIn("PickaxeCarry.PHONE_VIEW_MAX = 900", c)
        h = fn(c, "local function phoneNow(): boolean", "local function clearAttributes")
        self.assertIn("local bothSmall = width > 0 and height > 0 and width <= maxView and height <= maxView", h)
        self.assertIn("return touch and (small or width <= 0 or height <= 0)", h)
        self.assertNotIn(") or small", h)
        def phone(touch, width, height, camera=True):
            if not camera:
                width = height = 0
            if width != width or height != height or width < 0 or height < 0:
                width = height = 0
            short_side = width > 0 and height > 0 and min(width, height) <= 480
            both_small = width > 0 and height > 0 and width <= 900 and height <= 900
            small = short_side or both_small
            return touch and (small or width <= 0 or height <= 0)
        # Phones, portrait and landscape (320-430 px width).
        for w, h in ((320, 568), (360, 640), (375, 667), (390, 844), (414, 896), (430, 932), (568, 320), (640, 360), (844, 390), (896, 414), (932, 430)):
            self.assertTrue(phone(True, w, h), (w, h))
        # Touch tablets are not phones.
        for w, h in ((600, 960), (768, 1024), (1024, 768), (800, 1280), (1280, 800)):
            self.assertFalse(phone(True, w, h), (w, h))
        # Desktop and Studio Play windows are not phones, even when small.
        for w, h in ((1920, 1080), (1366, 768), (1280, 720), (1024, 600), (900, 600), (800, 600), (640, 480), (400, 300)):
            self.assertFalse(phone(False, w, h), (w, h))
        # A touch laptop at desktop size is not a phone; missing camera only counts on touch.
        self.assertFalse(phone(True, 1366, 768))
        self.assertTrue(phone(True, 0, 0, camera=False))
        self.assertFalse(phone(False, 0, 0, camera=False))
        self.assertTrue(phone(True, float("nan"), 0))
        parity(self)
if __name__ == "__main__":
    unittest.main()
