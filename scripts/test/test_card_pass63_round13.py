"""Pass 63 round 13: roster girls absent from the ore pools are listed exactly."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass63_pin import *

class T(unittest.TestCase):
    def test_pool_missing_roster_girls_reported(self) -> None:
        m = data_mismatches()
        expected = ["brannoc", "corin", "ines", "odile", "orla", "rook", "sable", "tamsin"]
        self.assertEqual(m["pool_missing"], expected)
        doc = report_text(self)
        self.assertIn("### Roster girls missing from GemkinPools open rows (8)", doc)
        listed = listed_under(doc, "### Roster girls missing from GemkinPools open rows (8)")
        self.assertEqual(sorted(listed), expected)

if __name__ == "__main__":
    unittest.main(verbosity=2)
