"""Pickaxe feel pass 3 round 9: shared per-stage swing read rows (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round09SwingRows(unittest.TestCase):
    def test_stage_swing_table_and_helper(self):
        j = code(JUICE)
        self.assertIn("PickaxeJuice.STAGE_SWING = {", j)
        self.assertIn('{ key = "down", sweep = 0, afterglow = 1.0, pop = 1.0, core = 0.42, frameHold = 1.0, barWarm = 0.10, hot = { 255, 246, 228 } },', j)
        self.assertIn('{ key = "left", sweep = -1, afterglow = 0.94, pop = 0.86, core = 0.52, frameHold = 0.90, barWarm = 0.18, hot = { 236, 246, 250 } },', j)
        self.assertIn('{ key = "right", sweep = 1, afterglow = 1.06, pop = 1.14, core = 0.64, frameHold = 1.12, barWarm = 0.32, hot = { 255, 232, 190 } },', j)
        self.assertIn("function PickaxeJuice.swingFeel(stage): any", j)
        fn = j[j.index("function PickaxeJuice.swingFeel"):j.index("function PickaxeJuice.feelSummary")]
        self.assertIn("local n = tonumber(stage) or 1", fn)
        self.assertIn("n = math.clamp(math.floor(n), 1, #PickaxeJuice.STAGE_SWING)", fn)
        self.assertIn("return PickaxeJuice.STAGE_SWING[n]", fn)
if __name__ == "__main__":
    unittest.main()
