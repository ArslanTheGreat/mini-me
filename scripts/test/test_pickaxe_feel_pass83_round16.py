"""Pickaxe feel pass 83 round 16: a stale drag never blocks the next swing (TEST ONLY)."""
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
class PickaxeFeelPass83Round16Test(unittest.TestCase):
    def test_round_16_no_stuck_drag(self):
        c = code(CLIENT)
        h = fn(c, "local function clearStaleTouch(): boolean", "local function close(list)")
        self.assertIn("clearTouchMemory()", h)
        self.assertIn("state.lastSwingFrame = nil", h)
        sw = fn(c, "local function swingSlash()", "local function impactStar")
        self.assertIn("clearStaleTouch()", sw)
        self.assertLess(sw.index("if tierKeyInHand() == nil then"), sw.index("clearStaleTouch()"))
        self.assertLess(sw.index("clearStaleTouch()"), sw.index("if state.touchDragging == true then"))
        # Lost drag at t=0: after 0.75 s the next swing clears it and arcs once.
        state = {"id": "f1", "drag": True, "wall": 0.0, "done": False, "arcs": 0, "frame": None}
        def stale(now):
            if state["id"] is None:
                return False
            if now - state["wall"] > 0.75:
                state.update(id=None, drag=False, wall=None)
                state["frame"] = None
                return True
            return False
        def slash(now):
            stale(now)
            if state["drag"]:
                return False
            if state["done"]:
                return False
            state["done"] = True
            state["arcs"] += 1
            return True
        self.assertFalse(slash(0.5))
        self.assertTrue(slash(0.9))
        self.assertFalse(state["drag"])
        self.assertEqual(state["arcs"], 1)
        parity(self)
if __name__ == "__main__":
    unittest.main()
