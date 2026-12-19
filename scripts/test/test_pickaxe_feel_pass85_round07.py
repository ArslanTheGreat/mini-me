"""Pickaxe feel pass 85 round 07: idle lane restores original hooks and clears no numbers (TEST ONLY)."""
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
class PickaxeFeelPass85Round07Test(unittest.TestCase):
    def test_round_07_idle_restore(self):
        c = code(CLIENT)
        wp = fn(c, "local function watchPanelOpen()", "local function unwrapPanelOpen")
        self.assertIn("if state.tool == nil then", wp)
        self.assertLess(wp.index("if state.tool == nil then"), wp.index("local beforeSerial = state.numberSerial"))
        self.assertIn("return original(...)", wp)
        uw = fn(c, "local function unwrapPanelOpen", "local function clearLook()")
        self.assertIn("_G[name] = record.original", uw)
        self.assertIn("panelHookRecords[name] = nil", uw)
        self.assertIn("if state.tool == nil then", c[c.index("local function watchPanelOpen()"):c.index("local function unwrapPanelOpen")])
        # Model idle wrapper: tool nil -> no clear, original value and args pass.
        live = {"cleared": 0}
        def original(a, b):
            return (a, b)
        def wrapper(tool, *args):
            if tool is None:
                return original(*args)
            live["cleared"] += 1
            return original(*args)
        self.assertEqual(wrapper(None, 1, 2), (1, 2))
        self.assertEqual(live["cleared"], 0)
        self.assertEqual(wrapper("pickaxe", 3, 4), (3, 4))
        self.assertEqual(live["cleared"], 1)
        parity(self)
if __name__ == "__main__":
    unittest.main()
