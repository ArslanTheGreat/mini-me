"""Pickaxe feel pass 83 round 13: touch cancelled or lost mid-drag clears on focus loss and after the lost timeout (TEST ONLY)."""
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
class PickaxeFeelPass83Round13Test(unittest.TestCase):
    def test_round_13_cancel_lost(self):
        c = code(CLIENT)
        self.assertIn("local TOUCH_LOST_SECONDS = 0.75", c)
        h = fn(c, "local function clearStaleTouch(): boolean", "local function close(list)")
        self.assertIn("(os.clock() - wall) > TOUCH_LOST_SECONDS", h)
        start = c.index("keep(UserInputService.TouchStarted:Connect(function(input)")
        end = c.index("for _, child in ipairs(character:GetChildren()) do", start)
        w = c[start:end]
        self.assertIn("keep(UserInputService.WindowFocusReleased:Connect(function()", w)
        focus = w[w.index("keep(UserInputService.WindowFocusReleased:Connect(function()"):]
        self.assertIn("clearTouchMemory()", focus)
        self.assertIn("state.lastSwingFrame = nil", focus)
        sw = fn(c, "local function swingSlash()", "local function impactStar")
        self.assertIn("clearStaleTouch()", sw)
        watcher = fn(c, 'character:GetAttributeChangedSignal("HG_SwingFrameNow")', 'character:GetAttributeChangedSignal("HG_ComboPhase")')
        self.assertIn("clearStaleTouch()", watcher)
        # Lost touch: drag clears after 0.75 s; a fresh tap works again.
        state = {"id": "finger", "drag": True, "wall": 10.0}
        def stale(now):
            if state["id"] is None:
                return False
            if isinstance(state["wall"], (int, float)) and (now - state["wall"]) > 0.75:
                state.update(id=None, drag=False, wall=None)
                return True
            return False
        self.assertFalse(stale(10.5))
        self.assertTrue(state["drag"])
        self.assertTrue(stale(10.8))
        self.assertFalse(state["drag"])
        self.assertIsNone(state["id"])
        parity(self)
if __name__ == "__main__":
    unittest.main()
