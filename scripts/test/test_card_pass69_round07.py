"""Target 2 every quoted string literal in the card lane has no Glimmer anywhere."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass69_pin import *

class T(unittest.TestCase):
    def test_every_lane_string_no_glimmer(self) -> None:
        report_text(self)
        strings = all_lane_strings()
        self.assertGreaterEqual(len(strings), 1000)
        bad = [(label, line, text) for label, line, text in strings if "glimmer" in text.lower()]
        self.assertEqual(bad, [])
        for label, line, text in strings:
            self.assertNotIn("W_Glimmer", text, f"{label}:{line}")
        self.assertEqual(lane_glimmer_lines(), [])

if __name__ == "__main__":
    unittest.main(verbosity=2)
