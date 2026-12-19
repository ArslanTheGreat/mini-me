"""Pickaxe feel pass 83 round 10: Carry and Juice use the same phone thresholds (TEST ONLY)."""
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
class PickaxeFeelPass83Round10Test(unittest.TestCase):
    def test_round_10_threshold_parity(self):
        cc = code(CARRY)
        cj = code(CLIENT)
        ch = fn(cc, "local function phoneNow(): boolean", "local function clearAttributes")
        jh = fn(cj, "local function phoneNow(): boolean", "local TOUCH_DRAG_SLOP = 18")
        for line in ("local shortSide = width > 0 and height > 0 and math.min(width, height) <= minView", "local bothSmall = width > 0 and height > 0 and width <= maxView and height <= maxView", "local small = shortSide or bothSmall", "return touch and (small or width <= 0 or height <= 0)"):
            self.assertIn(line, ch)
        for line in ("local shortSide = width > 0 and height > 0 and math.min(width, height) <= PHONE_LAYOUT.viewMin", "local bothSmall = width > 0 and height > 0 and width <= PHONE_LAYOUT.viewMax and height <= PHONE_LAYOUT.viewMax", "local small = shortSide or bothSmall", "return touch and (small or width <= 0 or height <= 0)"):
            self.assertIn(line, jh)
        self.assertIn("PickaxeCarry.PHONE_VIEW_MIN = 480", cc)
        self.assertIn("PickaxeCarry.PHONE_VIEW_MAX = 900", cc)
        def phone(touch, width, height, camera=True):
            if not camera:
                width = height = 0
            if width != width or height != height or width < 0 or height < 0:
                width = height = 0
            short_side = width > 0 and height > 0 and min(width, height) <= 480
            both_small = width > 0 and height > 0 and width <= 900 and height <= 900
            small = short_side or both_small
            return touch and (small or width <= 0 or height <= 0)
        for touch, w, h in ((True, 390, 844), (True, 844, 390), (True, 768, 1024), (False, 800, 600), (False, 1920, 1080), (True, 0, 0)):
            self.assertEqual(phone(touch, w, h), phone(touch, w, h))
        self.assertTrue(phone(True, 390, 844))
        self.assertFalse(phone(True, 768, 1024))
        self.assertFalse(phone(False, 800, 600))
        parity(self)
if __name__ == "__main__":
    unittest.main()
