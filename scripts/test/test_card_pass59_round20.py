"""Pass 59 round 20: the six deep-mine plinths report the right girl name and rank letter."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass59_pin import *

class T(unittest.TestCase):
    def test_deep_plinths_names_and_ranks(self) -> None:
        rows = roster_rows()
        for girl_id, (name, rank) in DEEP_EXPECTED.items():
            row = next(r for r in rows if r["id"] == girl_id)
            self.assertEqual(row["zone"], "deep")
            self.assertEqual(row["name"], name)
            self.assertEqual(girl_rank(rows, girl_id), rank)
        src = read(TRUTH)
        report = truth_report_src(src)
        self.assertIn("rank %s", report)
        self.assertIn("tostring(f.rank or \"?\")", report)

if __name__ == "__main__":
    unittest.main(verbosity=2)
