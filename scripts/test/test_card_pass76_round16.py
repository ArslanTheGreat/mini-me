"""every look line matches real roster look data"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass76_pin import *

class T(unittest.TestCase):
    def test_round16(self) -> None:
        doc = doc_text(self)
        self.assertIn("Target 4 already correct", doc)
        rows = contract_rows(contract_text(self))
        for row in roster_look_rows():
            self.assertEqual(rows[row["id"]][7], expected_look(row), row["id"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
