"""Pass 78 round 1: upload fill-in sheet exists with a top order line and one row per girl."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass78_pin import *

class T(unittest.TestCase):
    def test_upload_sheet_structure(self) -> None:
        doc = upload_text(self)
        top = "\n".join(doc.splitlines()[:8]).lower()
        self.assertIn("order", top)
        self.assertIn("first", top)
        self.assertIn("21", doc)
        rows = sheet_rows()
        self.assertEqual(len(rows), 43, f"need 43 rows, got {len(rows)}")
        self.assertEqual(sorted(r["girl"] for r in rows), sorted(roster_ids()))
        for r in rows:
            self.assertEqual(r["file"], f"{r['girl']}.jpg")

if __name__ == "__main__":
    unittest.main(verbosity=2)
