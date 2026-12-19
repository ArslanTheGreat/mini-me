"""Target 4 drift guard detects a roster girl with no obtainable path."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass64_pin import *

ROSTER_ART_PATHS = {r["id"]: f"assets/card-art/{r['id']}.jpg" for r in roster_rows()}

class T(unittest.TestCase):
    def test_drift_guard_flags_no_obtainable_path(self) -> None:
        report_text(self)
        rows = roster_rows()
        finds = find_rows()
        finds["sable"] = False
        bad = drift_violations(rows, ROSTER_ART_PATHS, finds, pool_ids())
        self.assertEqual(bad["no_path"], ["sable"])
        self.assertTrue(bad["rank_ok"] and bad["family_ok"])
        self.assertEqual(len(rows), 43)

if __name__ == "__main__":
    unittest.main(verbosity=2)
