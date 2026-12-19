"""Pickaxe feel pass 85 round 09: wrapper clear is after the panel opens, never before (TEST ONLY)."""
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
def server_points(pick, hits_before, needed=None):
    p = int(pick)
    h = int(hits_before)
    points = 1
    if p >= 3:
        points = 2
    progression = 1 + ((max(1, min(p, 8)) - 1) // 2)
    h += progression
    if p >= 2 and h % 3 == 0:
        h += 1
        points = 2
    if p >= 2 and h % 2 == 0:
        h += 1
        points = 2
    if needed is not None:
        h = min(h, needed)
    return points
class PickaxeFeelPass85Round09Test(unittest.TestCase):
    def test_round_09_after_open(self):
        c = code(CLIENT)
        wp = fn(c, "local function watchPanelOpen()", "local function unwrapPanelOpen")
        self.assertLess(wp.index("pcall(original, ...)"), wp.index("clearNumberPool(beforeSerial)"))
        self.assertIn("if result[1] then", wp)
        self.assertLess(wp.index("if result[1] then"), wp.index("clearNumberPool(beforeSerial)"))
        events = []
        state = {"panel": False, "numbers": 3}
        def original():
            state["panel"] = True
            events.append(("panel", state["panel"]))
            return "shown"
        def wrapper():
            r = original()
            events.append(("clear", state["panel"]))
            state["numbers"] = 0
            return r
        self.assertEqual(wrapper(), "shown")
        self.assertEqual(events, [("panel", True), ("clear", True)])
        self.assertEqual(state["numbers"], 0)
        parity(self)
if __name__ == "__main__":
    unittest.main()
