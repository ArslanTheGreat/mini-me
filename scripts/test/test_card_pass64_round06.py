"""Target 1 the reported per-girl proof covers all 43 one by one."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass64_pin import *

ROSTER_ART_PATHS = {r["id"]: f"assets/card-art/{r['id']}.jpg" for r in roster_rows()}

class T(unittest.TestCase):
    def test_report_one_by_one_43(self) -> None:
        doc = report_text(self)
        rows = roster_rows()
        girls = report_girls(doc)
        self.assertEqual(len(rows), 43)
        self.assertEqual(set(girls), {r["id"] for r in rows})
        for row in rows:
            line = girls[row["id"]]
            for token in ("page OK", "card OK", "edge OK", "detail OK", "art missing -> drawn fallback"):
                self.assertIn(token, line, row["id"])
        for token in ("Card audit pass 64", "TEST ONLY", "0 Studio Play frames", "no error", "no blank card", "full title"):
            self.assertIn(token, doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
