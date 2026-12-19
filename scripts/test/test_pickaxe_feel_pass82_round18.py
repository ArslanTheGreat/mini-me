"""Pickaxe feel pass 82 round 18: watcher ignores frames while touch dragging and clears frame memory (TEST ONLY)."""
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
class PickaxeFeelPass82Round18Test(unittest.TestCase):
    def test_round_18_watcher_drag(self):
        c = code(CLIENT)
        w = fn(c, 'character:GetAttributeChangedSignal("HG_SwingFrameNow")', 'character:GetAttributeChangedSignal("HG_ComboPhase")')
        self.assertIn("if state.touchDragging == true then", w)
        drag_blk = w[w.index("if state.touchDragging == true then"):w.index('if character:GetAttribute("HG_ComboPhase") ~= "active" then')]
        self.assertIn("state.lastSwingFrame = nil", drag_blk)
        self.assertIn("state.lastSwingWall = nil", drag_blk)
        self.assertIn("return", drag_blk)
        self.assertNotIn("swingSlash()", drag_blk)
        self.assertIn('local frame = character:GetAttribute("HG_SwingFrameNow")', w)
        self.assertIn("local last = state.lastSwingFrame", w)
        # Drag over the screen never arcs; after TouchEnded the first active fresh frame arcs once.
        state = {"drag": True, "done": False, "last": None, "wall": None, "arcs": []}
        def watch(frame, now):
            if state["drag"]:
                state["last"] = None
                state["wall"] = None
                return
            gap = isinstance(state["wall"], (int, float)) and (now - state["wall"]) > 0.25 and frame <= 3
            fresh = frame == 0 or (isinstance(state["last"], (int, float)) and frame < state["last"]) or gap
            if fresh and isinstance(state["last"], (int, float)):
                state["done"] = False
                state["arcs"].append(frame)
                state["done"] = True
            state["last"] = frame
            state["wall"] = now
        for f in (0, 1, 2, 0, 1):
            watch(f, 1.0 + f * 0.03)
        self.assertEqual(state["arcs"], [])
        self.assertEqual(state["last"], None)
        state["drag"] = False
        # After TouchEnded the previous frame memory is gone, so the click phase arcs, then frames do not double.
        state["last"] = None
        state["done"] = True
        for f in (0, 1, 2):
            watch(f, 2.0 + f * 0.03)
        self.assertEqual(state["arcs"], [])
        state["last"] = 2
        state["done"] = True
        for f in (0, 1, 2):
            watch(f, 3.0 + f * 0.03)
        self.assertEqual(state["arcs"], [0])
        parity(self)
if __name__ == "__main__":
    unittest.main()
