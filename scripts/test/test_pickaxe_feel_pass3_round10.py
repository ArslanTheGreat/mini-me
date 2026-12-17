"""Pickaxe feel pass 3 round 10: slash sweep order follows the stage (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round10SweepOrder(unittest.TestCase):
    def test_slash_sweeps_left_or_right_by_stage(self):
        c = code(CLIENT)
        sl = c[c.index("local function slash"):c.index("local function sparks")]
        self.assertIn("local swing = Juice.swingFeel(stage)", sl)
        self.assertIn("local sweep = finiteNumber(swing and swing.sweep, 0)", sl)
        self.assertIn("local order = if sweep < 0 then count - i else i - 1", sl)
        self.assertIn("local delay = order * stagger", sl)
        self.assertNotIn("local delay = (i - 1) * stagger", sl)
        self.assertLess(sl.index("local sweep = finiteNumber(swing and swing.sweep, 0)"), sl.index("for i, arc in ipairs(slot.parts) do"))
if __name__ == "__main__":
    unittest.main()
