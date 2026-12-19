"""Pickaxe feel pass 82 round 09: Juice adds UserInputService and the phoneNow helper (TEST ONLY)."""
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
class PickaxeFeelPass82Round09Test(unittest.TestCase):
    def test_round_09_juice_phone_helper(self):
        c = code(CLIENT)
        self.assertIn('local UserInputService = game:GetService("UserInputService")', c)
        h = fn(c, "local function phoneNow(): boolean", "local TOUCH_DRAG_SLOP = 18")
        self.assertIn("return UserInputService.TouchEnabled", h)
        self.assertIn("return camera.ViewportSize", h)
        self.assertIn("if width ~= width or height ~= height or width < 0 or height < 0 or math.abs(width) == math.huge or math.abs(height) == math.huge then", h)
        self.assertIn("local small = width > 0 and height > 0 and (math.min(width, height) <= 480 or math.max(width, height) <= 900)", h)
        self.assertIn("return (touch and (small or width <= 0 or height <= 0)) or small", h)
        self.assertLess(c.index("local function phoneNow(): boolean"), c.index("local gui = Instance.new"))
        self.assertLess(c.index("local function phoneNow(): boolean"), c.index("local function slash"))
        self.assertNotIn("SetAttribute", h)
        parity(self)
if __name__ == "__main__":
    unittest.main()
