"""Pickaxe feel pass 82 round 11: state, clearLook, releaseTool and watchCharacter reset touch drag memory (TEST ONLY)."""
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
class PickaxeFeelPass82Round11Test(unittest.TestCase):
    def test_round_11_touch_state_resets(self):
        c = code(CLIENT)
        st = fn(c, "local state = {", "local function close(list)")
        for line in ("touchId = nil,", "touchStart = nil,", "touchDragging = false,"):
            self.assertIn(line, st)
        self.assertLess(st.index("lastSwingWall = nil,"), st.index("touchId = nil,"))
        cl = fn(c, "local function clearLook()", "local function pickNow()")
        for line in ("state.touchId = nil", "state.touchStart = nil", "state.touchDragging = false"):
            self.assertIn(line, cl)
        self.assertLess(cl.index("state.lastSwingWall = nil"), cl.index("state.touchId = nil"))
        self.assertLess(cl.index("state.touchDragging = false"), cl.index("table.clear(seamHits)"))
        rt = fn(c, "local function releaseTool()", "local function watchDestroy(tool)")
        for line in ("state.touchId = nil", "state.touchStart = nil", "state.touchDragging = false"):
            self.assertIn(line, rt)
        self.assertLess(rt.index("state.touchDragging = false"), rt.index("state.impactBreaking = false"))
        head = fn(c, "local function watchCharacter(character)", "if humanoid then")
        for line in ("state.touchId = nil", "state.touchStart = nil", "state.touchDragging = false"):
            self.assertIn(line, head)
        self.assertLess(head.index("state.lastSwingFrame = nil"), head.index("state.touchId = nil"))
        self.assertLess(head.index("state.touchDragging = false"), head.index("local humanoid"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
