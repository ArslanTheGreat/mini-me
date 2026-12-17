"""Pickaxe feel pass 3 round 11: stage slash afterglow and pop scale (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round11AfterglowPop(unittest.TestCase):
    def test_afterglow_and_pop_by_stage(self):
        c = code(CLIENT)
        sl = c[c.index("local function slash"):c.index("local function sparks")]
        self.assertIn("local afterglow = math.clamp(finiteNumber(swing and swing.afterglow, 1), 0.7, 1.3)", sl)
        self.assertIn("seconds = seconds * afterglow", sl)
        self.assertIn("local pop = math.clamp(finiteNumber(swing and swing.pop, 1), 0.7, 1.4)", sl)
        self.assertIn("scaleFrom = math.clamp(1 + (scaleFrom - 1) * pop, 1, 1.6)", sl)
        self.assertLess(sl.index("seconds = seconds * afterglow"), sl.index("for i, arc in ipairs(slot.parts) do"))
        self.assertLess(sl.index("scaleFrom = math.clamp(1 + (scaleFrom - 1) * pop, 1, 1.6)"), sl.index("arc.Size = Vector3.new(length * scaleFrom"))
if __name__ == "__main__":
    unittest.main()
