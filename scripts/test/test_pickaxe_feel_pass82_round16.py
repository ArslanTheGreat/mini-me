"""Pickaxe feel pass 82 round 16: touch drag handlers track one input and clear swing arming on a drag (TEST ONLY)."""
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
class PickaxeFeelPass82Round16Test(unittest.TestCase):
    def test_round_16_touch_drag_handlers(self):
        c = code(CLIENT)
        start = c.index("keep(UserInputService.TouchStarted:Connect(function(input)")
        end = c.index("for _, child in ipairs(character:GetChildren()) do", start)
        w = c[start:end]
        self.assertIn("keep(UserInputService.TouchStarted:Connect(function(input)", w)
        self.assertIn("keep(UserInputService.TouchMoved:Connect(function(input)", w)
        self.assertIn("keep(UserInputService.TouchEnded:Connect(function(input)", w)
        self.assertIn("state.touchDragging = false", w)
        self.assertIn("(pos - startPos).Magnitude > TOUCH_DRAG_SLOP", w)
        self.assertIn("if state.touchId ~= nil and input ~= state.touchId then", w)
        self.assertIn("state.touchDragging = true", w)
        self.assertIn("state.swingSlashDone = false", w)
        self.assertLess(w.index("state.touchDragging = true"), w.index("state.touchId = nil", w.index("TouchEnded")))
        self.assertNotIn("swingSlash()", w)
        self.assertNotIn("HG_Swing", w)
        # Tap and drag model with an 18 px slop.
        def drag(points):
            start_pos = points[0]
            dragging = False
            for p in points[1:]:
                moved = ((p[0] - start_pos[0]) ** 2 + (p[1] - start_pos[1]) ** 2) ** 0.5
                if moved > 18:
                    dragging = True
            return dragging
        self.assertFalse(drag([(100, 100), (110, 108)]))
        self.assertTrue(drag([(100, 100), (130, 100)]))
        self.assertTrue(drag([(100, 100), (100, 125)]))
        parity(self)
if __name__ == "__main__":
    unittest.main()
