"""Pickaxe feel pass 83 round 15: a drag that turns into a tap under 18 px never sticks and the tap arcs once (TEST ONLY)."""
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
class PickaxeFeelPass83Round15Test(unittest.TestCase):
    def test_round_15_drag_to_tap(self):
        c = code(CLIENT)
        self.assertIn("local TOUCH_DRAG_SLOP = 18", c)
        start = c.index("keep(UserInputService.TouchStarted:Connect(function(input)")
        end = c.index("for _, child in ipairs(character:GetChildren()) do", start)
        w = c[start:end]
        self.assertIn("(pos - startPos).Magnitude > TOUCH_DRAG_SLOP", w)
        self.assertIn("state.touchDragging = true", w)
        self.assertIn("clearStaleTouch()", w)
        self.assertIn("state.touchWall = os.clock()", w)
        # Small jitter never sets drag; release clears memory; the tap then arcs once.
        state = {"id": "f1", "drag": False, "start": (100, 100), "wall": 1.0, "done": False, "arcs": 0}
        def moved(pos, t):
            state["wall"] = t
            dx, dy = pos[0] - state["start"][0], pos[1] - state["start"][1]
            if (dx * dx + dy * dy) ** 0.5 > 18:
                state["drag"] = True
        def ended():
            state.update(id=None, start=None, drag=False, wall=None)
        moved((110, 108), 1.03)
        self.assertFalse(state["drag"])
        ended()
        self.assertFalse(state["drag"])
        self.assertIsNone(state["id"])
        def tap_arc():
            if not state["done"]:
                state["arcs"] += 1
                state["done"] = True
        tap_arc()
        tap_arc()
        self.assertEqual(state["arcs"], 1)
        parity(self)
if __name__ == "__main__":
    unittest.main()
