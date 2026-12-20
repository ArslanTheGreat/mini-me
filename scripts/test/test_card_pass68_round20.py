"""Pass 68 report and drift guard complete with clean mirrors and exact 29 non-mine audit intact."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass68_pin import *

class T(unittest.TestCase):
    def test_report_and_guard_done(self) -> None:
        doc = report_text(self)
        self.assertEqual(len(roster_rows()), 43)
        self.assertIn("29 non-mine", doc.lower())
        self.assertIn("0 studio play frames", doc.lower())
        self.assertIn("drift guard", doc.lower())
        import card_pass68_guard as guard
        self.assertEqual(guard.errors(), [])

if __name__ == "__main__":
    unittest.main(verbosity=2)
