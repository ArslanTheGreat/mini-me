"""Pickaxe feel pass 77 round 17: reused slash slot hides its old arcs at once (TEST ONLY)."""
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
class PickaxeFeelPass77Round17Test(unittest.TestCase):
    def test_round_17_overlap_hides_old(self):
        sl = fn(code(CLIENT), "local function slash", "local function sparks")
        top = sl[sl.index("table.clear(slot.tweens)"):sl.index("local function cfgNum")]
        self.assertIn('if type(slot.parts) == "table" then', top)
        self.assertIn("for _, oldArc in ipairs(slot.parts) do", top)
        self.assertIn("if oldArc and oldArc.Parent then", top)
        self.assertIn("oldArc.Transparency = 1", top)
        self.assertLess(sl.index("table.clear(slot.tweens)"), sl.index("for _, oldArc in ipairs(slot.parts)"))
        self.assertLess(sl.index("oldArc.Transparency = 1"), sl.index("for i, arc in ipairs(slot.parts) do"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
