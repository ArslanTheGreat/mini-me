"""Target 3 overlap report lists all 59 pairs with distance and confusion mark."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass66_pin import *

class T(unittest.TestCase):
    def test_report_59_pairs(self) -> None:
        doc = report_text(self)
        lines = section_lines(doc, "### All 59 overlapping pairs (under 14 studs)")
        pairs = overlapping()
        self.assertEqual(len(lines), 59)
        self.assertEqual(len(pairs), 59)
        for p in pairs:
            hits = [l for l in lines if f"`{p['a']}`" in l and f"`{p['b']}`" in l and f"{p['d']:.2f} studs" in l]
            self.assertEqual(len(hits), 1, p)
            self.assertIn("confusing at 14", hits[0], p)
        self.assertIn("all 59 are close enough to confuse", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
