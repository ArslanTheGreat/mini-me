"""Target 4 drift guard test file covers obtainable path, totals sum 43 and artPath for every girl."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass64_pin import *

ROSTER_ART_PATHS = {r["id"]: f"assets/card-art/{r['id']}.jpg" for r in roster_rows()}

class T(unittest.TestCase):
    def test_drift_guard_present(self) -> None:
        doc = report_text(self)
        self.assertTrue(DRIFT.is_file(), "scripts/test/test_card_pass64_drift_guard.py must exist")
        guard = read(DRIFT)
        for token in ("obtainable", "rank", "family", "43", "artPath", "drift"):
            self.assertIn(token.lower(), guard.lower())
        self.assertEqual(drift_violations(roster_rows(), ROSTER_ART_PATHS, find_rows(), pool_ids()),
                         {"missing_art": [], "no_path": [], "rank_counts": EXPECTED_RANKS,
                          "family_counts": EXPECTED_FAMILIES, "rank_total": 43, "family_total": 43,
                          "rank_ok": True, "family_ok": True})
        self.assertIn("drift guard", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
