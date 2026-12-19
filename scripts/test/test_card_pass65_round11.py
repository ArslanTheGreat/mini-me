"""Target 3 per-girl report matches world label name and rank letter to card and page for all 43."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass65_pin import *

class T(unittest.TestCase):
    def test_report_all_43_label_match(self) -> None:
        doc = report_text(self)
        rows = roster_rows()
        ranks = rank_source()
        girls = report_girls(doc)
        self.assertEqual(len(rows), 43)
        self.assertEqual(set(girls), {r["id"] for r in rows})
        for r in rows:
            line = girls[r["id"]]
            self.assertIn(r["name"], line)
            self.assertIn(f"rank {ranks[r['rarity']]}", line)
            self.assertIn("world label OK", line)
            self.assertIn("card OK", line)
            self.assertIn("page OK", line)

if __name__ == "__main__":
    unittest.main(verbosity=2)
