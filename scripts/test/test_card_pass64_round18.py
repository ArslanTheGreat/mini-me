"""Target 4 drift guard detects rank or family totals that stop summing to 43."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass64_pin import *

ROSTER_ART_PATHS = {r["id"]: f"assets/card-art/{r['id']}.jpg" for r in roster_rows()}

class T(unittest.TestCase):
    def test_drift_guard_flags_totals_drift(self) -> None:
        report_text(self)
        rows = roster_rows()
        rank_bad = dict(EXPECTED_RANKS); rank_bad["Rough"] = 17
        family_bad = dict(EXPECTED_FAMILIES); family_bad["Umbra"] = 4
        a = drift_violations(rows, ROSTER_ART_PATHS, find_rows(), pool_ids(), rank_counts=rank_bad)
        b = drift_violations(rows, ROSTER_ART_PATHS, find_rows(), pool_ids(), family_counts=family_bad)
        self.assertFalse(a["rank_ok"])
        self.assertEqual(a["rank_total"], 42)
        self.assertFalse(b["family_ok"])
        self.assertEqual(b["family_total"], 42)
        self.assertEqual(sum(EXPECTED_RANKS.values()), 43)
        self.assertEqual(sum(EXPECTED_FAMILIES.values()), 43)

if __name__ == "__main__":
    unittest.main(verbosity=2)
