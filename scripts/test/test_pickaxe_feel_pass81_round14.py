"""Pickaxe feel pass 81 round 14: frame watcher treats a late frame after a long gap as fresh and updates its wall clock (TEST ONLY)."""
from __future__ import annotations
import re, unittest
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
class PickaxeFeelPass81Round14Test(unittest.TestCase):
    def test_round_14_watcher_late_click(self):
        c = code(CLIENT)
        w = fn(c, 'character:GetAttributeChangedSignal("HG_SwingFrameNow")', 'character:GetAttributeChangedSignal("HG_ComboPhase")')
        self.assertIn('local now = os.clock()', w)
        self.assertIn("gapFresh", w)
        self.assertIn("state.lastSwingWall = now", w)
        self.assertLess(w.index("state.lastSwingFrame = frame"), w.index("state.lastSwingWall = now"))
        self.assertLess(w.index("state.lastSwingWall = now"), w.index("end))"))
        def fresh(frame, last, wall, now):
            gap = isinstance(wall, (int, float)) and (now - wall) > 0.25
            gap_fresh = gap and frame <= 3
            return frame == 0 or (isinstance(last, (int, float)) and frame < last) or gap_fresh, gap
        self.assertEqual(fresh(21, 20, 10.0, 10.033), (False, False))
        self.assertEqual(fresh(1, 20, 10.0, 10.033), (True, False))
        self.assertEqual(fresh(2, 20, 10.0, 10.5), (True, True))
        self.assertEqual(fresh(9, 20, 10.0, 10.5), (True, True))
        self.assertEqual(fresh(9, 9, 10.0, 10.5), (False, True))
        self.assertEqual(fresh(21, 20, 10.0, 10.5), (False, True))
        self.assertEqual(fresh(3, 20, 10.0, 10.5), (True, True))
        self.assertEqual(fresh(5, None, None, 10.5), (False, False))
        parity(self)
if __name__ == "__main__":
    unittest.main()
