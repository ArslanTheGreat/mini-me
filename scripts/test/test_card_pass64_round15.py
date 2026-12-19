"""Target 3 every roster girl has at least one obtainable path today."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass64_pin import *

ROSTER_ART_PATHS = {r["id"]: f"assets/card-art/{r['id']}.jpg" for r in roster_rows()}

class T(unittest.TestCase):
    def test_all_43_obtainable_path(self) -> None:
        doc = report_text(self)
        rows = roster_rows()
        paths = obtainable_rows(rows)
        self.assertEqual(len(rows), 43)
        missing = sorted(gid for gid, p in paths.items() if not p["any"])
        self.assertEqual(missing, [])
        for row in rows:
            gid = row["id"]
            self.assertTrue(paths[gid]["find"] or paths[gid]["pool"], gid)
        for gid in EIGHT:
            self.assertTrue(paths[gid]["find"], gid)
        self.assertIn("all 43 girls have an obtainable path", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
