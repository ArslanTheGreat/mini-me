"""Target 3 report keeps save, HUD and Gemkin data untouched as report only."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass68_pin import *

class T(unittest.TestCase):
    def test_report_read_only(self) -> None:
        doc = report_text(self)
        self.assertIn("gemkin data untouched", doc.lower())
        self.assertIn("hud untouched", doc.lower())
        self.assertIn("save.luau", doc.lower())
        self.assertIn("report only", doc.lower())
        self.assertIn("outside-lane", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
