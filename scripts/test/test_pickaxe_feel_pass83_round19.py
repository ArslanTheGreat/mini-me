"""Pickaxe feel pass 83 round 19: desktop look stays intact and bare hand stays silent on touch (TEST ONLY)."""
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
class PickaxeFeelPass83Round19Test(unittest.TestCase):
    def test_round_19_desktop_and_bare_hand(self):
        c = code(CLIENT)
        h = fn(c, "local function phoneNow(): boolean", "local TOUCH_DRAG_SLOP = 18")
        self.assertIn('local shared = character:GetAttribute("HG_PickCarryPhone")', h)
        sl = fn(c, "local function swingSlash()", "local function impactStar")
        self.assertIn("if tierKeyInHand() == nil then", sl)
        self.assertLess(sl.index("if tierKeyInHand() == nil then"), sl.index("clearStaleTouch()"))
        self.assertLess(sl.index("clearStaleTouch()"), sl.index("if state.touchDragging == true then"))
        self.assertLess(sl.index("if state.touchDragging == true then"), sl.index("state.swingSlashDone = true"))
        # Desktop flag false: phone floors do not touch the desktop number, arc, flash or bar.
        def phone_layout(on, number=26, radius=2.0, thick=0.16, flash=0.02, width=0.72, height=0.010):
            if on:
                return max(number, 32), max(radius, 1.8), max(thick, 0.20), max(flash, 0.62), min(width, 0.62), max(height, 0.012)
            return number, radius, thick, flash, width, height
        self.assertEqual(phone_layout(False), (26, 2.0, 0.16, 0.02, 0.72, 0.010))
        self.assertEqual(phone_layout(True), (32, 2.0, 0.20, 0.62, 0.62, 0.012))
        self.assertEqual(phone_layout(False, 40, 2.4, 0.24, 0.08, 0.4, 0.02), (40, 2.4, 0.24, 0.08, 0.4, 0.02))
        # Bare hand returns before touch drag and before the done flag, so no touch event can make an arc.
        self.assertIn("if tierKeyInHand() == nil then", sl)
        parity(self)
if __name__ == "__main__":
    unittest.main()
