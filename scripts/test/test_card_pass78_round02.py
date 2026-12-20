"""Pass 78 round 2: the 21 missing girls come first and show none in the current id column."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass78_pin import *

class T(unittest.TestCase):
    def test_missing_first(self) -> None:
        rows = sheet_rows()
        missing = missing_girls()
        self.assertEqual(len(missing), 21)
        self.assertEqual([r["girl"] for r in rows[:21]], missing)
        for r in rows[:21]:
            self.assertEqual(r["current"], "none")
        self.assertEqual(set(r["girl"] for r in rows[21:]), set(have_girls()))

if __name__ == "__main__":
    unittest.main(verbosity=2)
