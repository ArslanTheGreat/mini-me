"""Pass 59 round 17: the FindTruth report row prints the girl name and the rank letter."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass59_pin import *

class T(unittest.TestCase):
    def test_truth_report_prints_rank(self) -> None:
        src = read(TRUTH)
        self.assertEqual(TRUTH.read_text(encoding="utf-8"), MAP_TRUTH.read_text(encoding="utf-8"))
        report = truth_report_src(src)
        self.assertIn('"[Find]   %s | %s | rank %s | check (%.0f, %.0f, %.0f) | part %s | %.1f studs | %s"', report)
        self.assertIn('f.id, f.name, tostring(f.rank or "?"), f.pos.X, f.pos.Y, f.pos.Z,', report)
        self.assertIn('label.Text = f.name .. "  -  " .. tostring(f.rank or "?")', src)

if __name__ == "__main__":
    unittest.main(verbosity=2)
