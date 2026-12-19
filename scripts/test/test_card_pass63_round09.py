"""Pass 63 round 09: all 43 ids are unique and every row has name, family and rarity."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass63_pin import *

class T(unittest.TestCase):
    def test_id_integrity_and_required_fields(self) -> None:
        rows = roster_rows()
        ids = [r["id"] for r in rows]
        self.assertEqual(len(rows), 43)
        self.assertEqual(len(set(ids)), 43)
        self.assertEqual(data_mismatches()["missing_fields"], [])
        doc = report_text(self)
        self.assertIn("Ids: 43 rows, 43 unique ids, 0 duplicate ids, 0 missing required fields.", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
