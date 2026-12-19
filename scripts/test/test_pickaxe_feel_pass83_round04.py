"""Pickaxe feel pass 83 round 04: Juice phoneNow shares the Carry phone attribute before its own viewport read (TEST ONLY)."""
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
class PickaxeFeelPass83Round04Test(unittest.TestCase):
    def test_round_04_juice_shared_attr(self):
        c = code(CLIENT)
        h = fn(c, "local function phoneNow(): boolean", "local TOUCH_DRAG_SLOP = 18")
        self.assertIn('local shared = character:GetAttribute("HG_PickCarryPhone")', h)
        self.assertIn('if type(shared) == "boolean" then', h)
        self.assertIn("return shared", h)
        self.assertIn('local character = player.Character', h)
        self.assertLess(h.index('local shared = character:GetAttribute("HG_PickCarryPhone")'), h.index("return UserInputService.TouchEnabled"))
        def resolved(shared, touch, width, height):
            if isinstance(shared, bool):
                return shared
            short = width > 0 and height > 0 and min(width, height) <= 480
            both = width > 0 and height > 0 and width <= 900 and height <= 900
            return touch and ((short or both) or width <= 0 or height <= 0)
        # Carry's flag wins over the local read, so the two files agree mid-swing.
        self.assertTrue(resolved(True, False, 1920, 1080))
        self.assertFalse(resolved(False, True, 800, 360))
        self.assertTrue(resolved(None, True, 800, 360))
        self.assertFalse(resolved(None, False, 400, 300))
        parity(self)
if __name__ == "__main__":
    unittest.main()
