"""Target 1 reports every close pair under 14 studs with exact coordinates."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass65_pin import *

class T(unittest.TestCase):
    def test_close_pairs_coords(self) -> None:
        doc = report_text(self)
        pairs = close_pairs()
        self.assertEqual(len(pairs), 59)
        lines = report_pairs(doc)
        self.assertEqual(len(lines), 59)
        for p in pairs:
            self.assertEqual(sum(1 for l in lines if f"`{p['a']}`" in l and f"`{p['b']}`" in l and p["pa"] in l and p["pb"] in l), 1, p)
        self.assertEqual(pairs[0]["d"], 5.0)
        self.assertEqual(pairs[0]["a"], "anwe")
        self.assertEqual(pairs[0]["b"], "coby")
        self.assertIn("59 pairs", doc)
        self.assertIn("(4064.0, 0.0, 798.0)", doc)
        self.assertIn("(4069.0, 0.0, 798.0)", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
