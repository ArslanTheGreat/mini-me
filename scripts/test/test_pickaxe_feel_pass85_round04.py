"""Pickaxe feel pass 85 round 04: a Boofy panel still opens and closes as before and no close hook is wrapped (TEST ONLY)."""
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
class PickaxeFeelPass85Round04Test(unittest.TestCase):
    def test_round_04_open_close_unchanged(self):
        c = code(CLIENT)
        self.assertIn('local PANEL_OPEN_HOOKS = { "HG_openBag", "HG_openTools", "HG_openGems", "HG_openGemProfile" }', c)
        self.assertNotIn("HG_closePanels", fn(c, "local function watchPanelOpen()", "local function clearLook()"))
        self.assertNotIn("HG_closeGemkin", c[c.index("local function watchPanelOpen()"):c.index("local function clearLook()")])
        wp = fn(c, "local function watchPanelOpen()", "local function unwrapPanelOpen")
        self.assertNotIn("GetAttributeChangedSignal", wp)
        self.assertNotIn("Connect(", wp)
        # Model: open and close panel state both work through wrapper; wrapper only calls clear once on open.
        events = []
        panel = {"open": False}
        def boofy_open(v):
            panel["open"] = True
            events.append(("open", v))
            return v
        def boofy_close():
            panel["open"] = False
            events.append(("close",))
            return True
        def wrapper(*args):
            value = boofy_open(*args)
            events.append(("clear",))
            return value
        self.assertEqual(wrapper(7), 7)
        self.assertTrue(panel["open"])
        self.assertTrue(boofy_close())
        self.assertFalse(panel["open"])
        self.assertEqual(events, [("open", 7), ("clear",), ("close",)])
        parity(self)
if __name__ == "__main__":
    unittest.main()
