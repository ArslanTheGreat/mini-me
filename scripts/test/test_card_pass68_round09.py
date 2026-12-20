"""Target 3 report lists outside-lane glimmer references read-only with files and lines."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass68_pin import *

class T(unittest.TestCase):
    def test_report_outside_glimmer(self) -> None:
        doc = report_text(self)
        outside = outside_glimmer_lines()
        self.assertTrue(len(outside) >= 8)
        for rel, line_no, text in outside:
            self.assertIn(rel, doc)
            self.assertIn(text, doc)
        self.assertIn("report only", doc.lower())
        self.assertIn("do not edit save.luau", doc.lower())
        for path in (SAVE, WALLET, HUD_CLIENT):
            self.assertTrue(path.exists())

if __name__ == "__main__":
    unittest.main(verbosity=2)
