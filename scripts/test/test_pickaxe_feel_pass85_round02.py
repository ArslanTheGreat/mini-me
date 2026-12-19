"""Pickaxe feel pass 85 round 02: panel wrapper passes every argument and returns every value (TEST ONLY)."""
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
class PickaxeFeelPass85Round02Test(unittest.TestCase):
    def test_round_02_args_and_returns(self):
        c = code(CLIENT)
        wp = fn(c, "local function watchPanelOpen()", "local function unwrapPanelOpen")
        self.assertIn("wrapper = function(...)", wp)
        self.assertIn("return table.unpack(result, 2, result.n)", wp)
        self.assertIn("table.pack(pcall(original, ...))", wp)
        def original(a, b, cflag=None):
            return ("ok", a + b, cflag, None)
        def wrapper(*args):
            result = (True, original(*args))
            return result[1], result[2:]
        # model table.pack slicing
        def pass_through(*args):
            vals = original(*args)
            packed = [True] + list(vals)
            return tuple(packed[1:])
        self.assertEqual(pass_through(2, 3, "x"), ("ok", 5, "x", None))
        self.assertEqual(pass_through(1, 1), ("ok", 2, None, None))
        parity(self)
if __name__ == "__main__":
    unittest.main()
