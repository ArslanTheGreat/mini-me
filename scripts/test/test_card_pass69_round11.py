"""Target 3 Config legacy Glimmer reference is a comment only and cannot show Glimmer to a player."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass69_pin import *

class T(unittest.TestCase):
    def test_config_alias_not_visible(self) -> None:
        doc = report_text(self)
        lines = legacy_lines(CONFIG)
        self.assertEqual(len(lines), 1)
        self.assertEqual(lines[0][0], 304)
        self.assertTrue(lines[0][1].startswith("--"))
        self.assertIn("expPerSeamCut = 3", read(CONFIG))
        self.assertNotIn("glimmerPerSeamCut", read(CONFIG))
        self.assertIn("Config.luau", doc)
        self.assertIn("cannot put the word glimmer", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
