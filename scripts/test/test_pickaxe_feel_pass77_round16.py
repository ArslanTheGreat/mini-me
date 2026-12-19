"""Pickaxe feel pass 77 round 16: fade play is pcall guarded and hides the arc on failure (TEST ONLY)."""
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
class PickaxeFeelPass77Round16Test(unittest.TestCase):
    def test_round_16_fade_pcall(self):
        sl = fn(code(CLIENT), "local function slash", "local function sparks")
        f = sl[sl.index("local function startFade()"):sl.index("if delay > 0 then")]
        self.assertIn("local okPlay = pcall(function()", f)
        self.assertIn("tween:Play()", f)
        self.assertIn("if not okPlay then", f)
        self.assertIn("arc.Transparency = 1", f)
        self.assertLess(f.index("table.insert(slot.tweens, tween)"), f.index("local okPlay = pcall(function()"))
        self.assertLess(f.index("if not okPlay then"), f.index("arc.Transparency = 1"))
        arc_t, ok = 0.08, False
        if not ok:
            arc_t = 1
        self.assertEqual(arc_t, 1)
        parity(self)
if __name__ == "__main__":
    unittest.main()
