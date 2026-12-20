"""Target 3 DiverIntro alias checks legacy boolean and awards exp, never displays Glimmer."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass69_pin import *

class T(unittest.TestCase):
    def test_diver_alias_not_visible(self) -> None:
        doc = report_text(self)
        lines = legacy_lines(DIVER)
        self.assertEqual(len(lines), 1)
        self.assertEqual(lines[0][0], 159)
        text = lines[0][1]
        self.assertIn("not part.exp and not part.glimmer", text)
        self.assertIn('wallet.add(player,"exp",20,"first partner")', text)
        self.assertNotIn('"glimmer"', text.lower())
        self.assertIn("DiverIntro.luau", doc)
        self.assertIn("DiverIntro.luau:159", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
