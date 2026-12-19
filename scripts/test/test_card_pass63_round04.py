"""Pass 63 round 04: missing art is reported and no art file is edited or invented."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass63_pin import *

class T(unittest.TestCase):
    def test_art_dir_untouched_and_report_lists_each_girl_path(self) -> None:
        files = sorted(p.name for p in ASSETS.iterdir() if p.is_file())
        self.assertEqual(files, ["README.txt"])
        doc = report_text(self)
        listed = report_missing(doc)
        rows = roster_rows()
        for row in rows:
            self.assertIn(f"assets/card-art/{row['id']}.jpg", listed)
        self.assertIn("do not edit art", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
