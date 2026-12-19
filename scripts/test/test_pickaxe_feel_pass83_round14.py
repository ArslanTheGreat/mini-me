"""Pickaxe feel pass 83 round 14: second finger while dragging keeps the first drag and does not clear it (TEST ONLY)."""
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
class PickaxeFeelPass83Round14Test(unittest.TestCase):
    def test_round_14_second_finger(self):
        c = code(CLIENT)
        start = c.index("keep(UserInputService.TouchStarted:Connect(function(input)")
        end = c.index("for _, child in ipairs(character:GetChildren()) do", start)
        w = c[start:end]
        ts = w[w.index("keep(UserInputService.TouchStarted:Connect(function(input)"):w.index("keep(UserInputService.TouchMoved")]
        tm = w[w.index("keep(UserInputService.TouchMoved:Connect(function(input)"):w.index("keep(UserInputService.TouchEnded")]
        te = w[w.index("keep(UserInputService.TouchEnded:Connect(function(input)"):w.index("keep(UserInputService.WindowFocusReleased")]
        for blk in (ts, tm, te):
            self.assertIn("if state.touchId ~= nil and input ~= state.touchId then", blk)
            self.assertIn("return", blk)
        self.assertLess(ts.index("clearStaleTouch()"), ts.index("if state.touchId ~= nil and input ~= state.touchId then"))
        self.assertLess(ts.index("if state.touchId ~= nil and input ~= state.touchId then"), ts.index("state.touchId = input"))
        # First finger drags; second finger starts, moves and ends; primary drag stays until the first finger ends.
        state = {"id": "f1", "drag": True, "start": (100, 100), "wall": 1.0}
        def started(inp, t):
            if state["id"] is not None and inp != state["id"]:
                return
            state.update(id=inp, drag=False, start=(100, 100), wall=t)
        def moved(inp, pos, t):
            if state["id"] is not None and inp != state["id"]:
                return
            if state["id"] is None:
                return
            state["wall"] = t
            if abs(pos[0] - state["start"][0]) > 18 or abs(pos[1] - state["start"][1]) > 18:
                state["drag"] = True
        def ended(inp):
            if state["id"] is not None and inp != state["id"]:
                return
            state.update(id=None, start=None, drag=False, wall=None)
        started("f2", 1.1)
        moved("f2", (300, 300), 1.12)
        ended("f2")
        self.assertEqual(state["id"], "f1")
        self.assertTrue(state["drag"])
        ended("f1")
        self.assertEqual(state["id"], None)
        self.assertFalse(state["drag"])
        parity(self)
if __name__ == "__main__":
    unittest.main()
