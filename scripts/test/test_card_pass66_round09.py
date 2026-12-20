"""Target 3 recommends minimum spacing and lists pairs that would need to move (report only)."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass66_pin import *

class T(unittest.TestCase):
    def test_report_recommendation_and_moves(self) -> None:
        doc = report_text(self)
        self.assertIn("recommended minimum spacing: 28 studs", doc.lower())
        moves = moving_pairs()
        self.assertEqual(len(moves), 94)
        lines = section_lines(doc, "### Pairs that would move at 28 stud minimum (94)")
        self.assertEqual(len(lines), 94)
        for p in moves:
            self.assertTrue(any(f"`{p['a']}`" in l and f"`{p['b']}`" in l and f"{p['d']:.2f} studs" in l for l in lines), p)
        self.assertIn("report only", doc.lower())
        self.assertIn("no placement moved", doc.lower())
        self.assertEqual(len(NON_MINE), 29)

if __name__ == "__main__":
    unittest.main(verbosity=2)
