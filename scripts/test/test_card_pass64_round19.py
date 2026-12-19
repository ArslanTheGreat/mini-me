"""Target 4 drift guard detects a roster girl with no artPath."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass64_pin import *

ROSTER_ART_PATHS = {r["id"]: f"assets/card-art/{r['id']}.jpg" for r in roster_rows()}

class T(unittest.TestCase):
    def test_drift_guard_flags_missing_art_path(self) -> None:
        report_text(self)
        rows = roster_rows()
        paths = dict(ROSTER_ART_PATHS)
        paths["ines"] = ""
        bad = drift_violations(rows, paths, find_rows(), pool_ids())
        self.assertEqual(bad["missing_art"], ["ines"])
        self.assertTrue(bad["rank_ok"] and bad["family_ok"])
        roster = read(ROSTER)
        self.assertIn("function Roster.artPathFor(id)", roster)
        self.assertIn("g.artPath = Roster.artPathFor(g.id)", roster)
        self.assertIn("Roster.hasFindPath(g)", roster)

if __name__ == "__main__":
    unittest.main(verbosity=2)
