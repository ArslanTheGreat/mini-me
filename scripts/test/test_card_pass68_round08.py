"""Target 3 report lists every lane glimmer reference and every lane exp use."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass68_pin import *

class T(unittest.TestCase):
    def test_report_lane_glimmer_and_exp(self) -> None:
        doc = report_text(self)
        gl = lane_glimmer_lines()
        self.assertEqual(gl, [])
        exp_lines = lane_exp_lines()
        self.assertTrue(len(exp_lines) >= 4)
        for label, line_no, text in exp_lines:
            self.assertIn(label, doc)
            self.assertIn(text, doc)
        self.assertIn("lane glimmer references: 0", doc.lower())
        self.assertIn("every place glimmer is still referenced in your lane", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
