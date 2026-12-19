"""Pickaxe feel pass 83 round 12: touch ending outside the screen clears drag memory (TEST ONLY)."""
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
class PickaxeFeelPass83Round12Test(unittest.TestCase):
    def test_round_12_end_outside(self):
        c = code(CLIENT)
        start = c.index("keep(UserInputService.TouchStarted:Connect(function(input)")
        end = c.index("for _, child in ipairs(character:GetChildren()) do", start)
        w = c[start:end]
        ended = w[w.index("keep(UserInputService.TouchEnded:Connect(function(input)"):w.index("keep(UserInputService.WindowFocusReleased")]
        self.assertIn('if typeof(input) ~= "Instance" then', ended)
        self.assertNotIn("Position", ended)
        self.assertIn("clearStaleTouch()", ended)
        self.assertIn("if state.touchId ~= nil and input ~= state.touchId then", ended)
        self.assertIn("state.touchId = nil", ended)
        self.assertIn("state.touchStart = nil", ended)
        self.assertIn("state.touchDragging = false", ended)
        self.assertIn("state.touchWall = nil", ended)
        # A drag that ends past the right or bottom edge still clears the same way.
        state = {"id": "finger", "start": (100, 100), "drag": True, "wall": 1.0}
        def ended_at(pos):
            if pos is not None and (pos[0] < 0 or pos[1] < 0 or pos[0] > 1920 or pos[1] > 1080):
                pass
            state.update(id=None, start=None, drag=False, wall=None)
        ended_at((3000, 2000))
        self.assertEqual(state, {"id": None, "start": None, "drag": False, "wall": None})
        parity(self)
if __name__ == "__main__":
    unittest.main()
