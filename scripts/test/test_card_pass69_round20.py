"""Pass 69 drift guard, report and 29 non-mine roster remain complete."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass69_pin import *

class T(unittest.TestCase):
    def test_final_guard_and_report(self) -> None:
        doc = report_text(self)
        self.assertEqual(len(roster_rows()), 43)
        self.assertIn("29 non-mine", doc.lower())
        self.assertIn("lumen stays separate", doc.lower())
        import card_pass68_guard as guard
        self.assertEqual(guard.errors(), [])
        self.assertTrue((Path(__file__).resolve().parent / "test_card_pass68_currency_guard.py").is_file())

if __name__ == "__main__":
    unittest.main(verbosity=2)
