"""no two girls share the same look sentence"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass76_pin import *

class T(unittest.TestCase):
    def test_round17(self) -> None:
        doc = doc_text(self)
        self.assertIn("Target 4 already correct", doc)
        rows = contract_rows(contract_text(self))
        looks = [rows[g][7] for g in roster_ids()]
        self.assertEqual(len(looks), 43)
        self.assertEqual(len(set(looks)), 43)


if __name__ == "__main__":
    unittest.main(verbosity=2)
