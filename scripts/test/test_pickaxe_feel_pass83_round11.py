"""Pickaxe feel pass 83 round 11: Juice touch memory resets include touchWall and clear helpers (TEST ONLY)."""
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
class PickaxeFeelPass83Round11Test(unittest.TestCase):
    def test_round_11_touch_wall_resets(self):
        c = code(CLIENT)
        st = fn(c, "local state = {", "local function clearTouchMemory")
        self.assertIn("touchWall = nil,", st)
        self.assertLess(st.index("touchDragging = false,"), st.index("touchWall = nil,"))
        helper = fn(c, "local function clearTouchMemory()", "local function close(list)")
        self.assertIn("state.touchId = nil", helper)
        self.assertIn("state.touchStart = nil", helper)
        self.assertIn("state.touchDragging = false", helper)
        self.assertIn("state.touchWall = nil", helper)
        self.assertIn("local function clearStaleTouch(): boolean", helper)
        self.assertIn('if type(wall) ~= "number" or wall ~= wall or math.abs(wall) == math.huge or (os.clock() - wall) > TOUCH_LOST_SECONDS then', helper)
        self.assertIn("clearTouchMemory()", helper)
        self.assertIn("state.lastSwingFrame = nil", helper)
        cl = fn(c, "local function clearLook()", "local function pickNow()")
        self.assertIn("state.touchWall = nil", cl)
        self.assertLess(cl.index("state.touchDragging = false"), cl.index("state.touchWall = nil"))
        rt = fn(c, "local function releaseTool()", "local function watchDestroy(tool)")
        self.assertIn("state.touchWall = nil", rt)
        head = fn(c, "local function watchCharacter(character)", "if humanoid then")
        self.assertIn("state.touchWall = nil", head)
        parity(self)
if __name__ == "__main__":
    unittest.main()
