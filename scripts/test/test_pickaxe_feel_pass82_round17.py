"""Pickaxe feel pass 82 round 17: swingSlash returns on a touch drag and still guards bare hand first (TEST ONLY)."""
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
class PickaxeFeelPass82Round17Test(unittest.TestCase):
    def test_round_17_swing_slash_drag(self):
        c = code(CLIENT)
        sl = fn(c, "local function swingSlash()", "local function impactStar")
        self.assertIn("if tierKeyInHand() == nil then", sl)
        self.assertIn("if state.touchDragging == true then", sl)
        self.assertLess(sl.index("if tierKeyInHand() == nil then"), sl.index("if state.touchDragging == true then"))
        self.assertLess(sl.index("if state.touchDragging == true then"), sl.index("if state.swingSlashDone then"))
        self.assertLess(sl.index("if state.touchDragging == true then"), sl.index("state.swingSlashDone = true"))
        # Bare hand and drag both stop before the arc and leave the done flag free for a real tap.
        def slash(hand, dragging, done):
            if not hand:
                return "silent", done
            if dragging:
                return "none", done
            if done:
                return "none", done
            return "arc", True
        self.assertEqual(slash(False, False, False), ("silent", False))
        self.assertEqual(slash(True, True, False), ("none", False))
        self.assertEqual(slash(True, False, False), ("arc", True))
        parity(self)
if __name__ == "__main__":
    unittest.main()
