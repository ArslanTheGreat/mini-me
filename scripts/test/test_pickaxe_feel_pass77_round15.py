"""Pickaxe feel pass 77 round 15: destroyed arc takes no fade tween (TEST ONLY)."""
from __future__ import annotations
import math, re, unittest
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
class PickaxeFeelPass77Round15Test(unittest.TestCase):
    def test_round_15_fade_parent_guard(self):
        sl = fn(code(CLIENT), "local function slash", "local function sparks")
        f = sl[sl.index("local function startFade()"):sl.index("if delay > 0 then")]
        self.assertIn("if slot.token ~= token then", f)
        self.assertIn('if typeof(arc) ~= "Instance" or not arc.Parent then', f)
        self.assertIn("return", f)
        self.assertLess(f.index("if slot.token ~= token then"), f.index('if typeof(arc) ~= "Instance" or not arc.Parent then'))
        self.assertLess(f.index('if typeof(arc) ~= "Instance" or not arc.Parent then'), f.index("local baseSize = Vector3.new(length, thin, slashDepth)"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
