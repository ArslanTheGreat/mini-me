"""Pickaxe feel pass 85 round 01: panel wrapper runs the original first and clears once after a successful open (TEST ONLY)."""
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
class PickaxeFeelPass85Round01Test(unittest.TestCase):
    def test_round_01_original_first(self):
        c = code(CLIENT)
        wp = fn(c, "local function watchPanelOpen()", "local function unwrapPanelOpen")
        self.assertIn("local beforeSerial = state.numberSerial", wp)
        self.assertIn("local result = table.pack(pcall(original, ...))", wp)
        self.assertIn("if result[1] then", wp)
        self.assertLess(wp.index("pcall(original, ...)"), wp.index("clearNumberPool(beforeSerial)"))
        self.assertIn("clearNumberPool(beforeSerial)", wp)
        self.assertEqual(wp.count("clearNumberPool(beforeSerial)"), 1)
        calls = []
        live = {"numbers": 2}
        def original(x, y):
            calls.append(("open", x, y, dict(live)))
            return "opened"
        def clear(before):
            calls.append(("clear", before))
            live["numbers"] = 0
        def wrapper(*args):
            before = 0
            result = original(*args)
            clear(before)
            return result
        self.assertEqual(wrapper("a", 2), "opened")
        self.assertEqual(calls[0], ("open", "a", 2, {"numbers": 2}))
        self.assertEqual(calls[1], ("clear", 0))
        self.assertEqual(live["numbers"], 0)
        parity(self)
if __name__ == "__main__":
    unittest.main()
