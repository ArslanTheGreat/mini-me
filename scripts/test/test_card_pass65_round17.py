"""Target 1 spacing computed from the 29 non-mine spots matches the report."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass65_pin import *

class T(unittest.TestCase):
    def test_spacing_29_pairs_match(self) -> None:
        doc = report_text(self)
        pairs = close_pairs()
        self.assertEqual(len(NON_MINE), 29)
        self.assertEqual(len(pairs), 59)
        lines = report_pairs(doc)
        for p in pairs:
            self.assertTrue(any(f"`{p['a']}`" in l and f"`{p['b']}`" in l and f"{p['d']:.2f} studs" in l for l in lines), p)
        self.assertLess(min(p["d"] for p in pairs), MEET_RADIUS)
        self.assertEqual(min(p["d"] for p in pairs), 5.0)
        self.assertIn("none may sit within 14 studs", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
