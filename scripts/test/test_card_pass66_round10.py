"""Target 3 extra 14 to 28 stud pairs are reported separately from the 59 overlaps."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass66_pin import *

class T(unittest.TestCase):
    def test_extra_move_pairs(self) -> None:
        doc = report_text(self)
        extra = [p for p in moving_pairs() if p["d"] >= 14.0]
        self.assertEqual(len(extra), 35)
        self.assertEqual(len(overlapping()) + len(extra), 94)
        self.assertIn("### Additional pairs between 14 and 28 studs (35)", doc)
        lines = section_lines(doc, "### Additional pairs between 14 and 28 studs (35)")
        self.assertEqual(len(lines), 35)
        for p in extra:
            self.assertTrue(any(f"`{p['a']}`" in l and f"`{p['b']}`" in l and f"{p['d']:.2f} studs" in l for l in lines), p)
        self.assertIn("(4064.0, 0.0, 798.0)", doc)
        self.assertIn("(4069.0, 0.0, 798.0)", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
