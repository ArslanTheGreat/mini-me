"""Pass 63 round 11: extra GemkinMining ids are reported against the roster, not hidden."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass63_pin import *

class T(unittest.TestCase):
    def test_mining_extras_reported(self) -> None:
        m = data_mismatches()
        self.assertEqual(m["mining_extra"], ["halo", "isolde", "nellmoon", "oren", "roselle", "sakura", "vireo"])
        self.assertEqual(m["mining_missing"], [])
        doc = report_text(self)
        self.assertIn("### GemkinMining ids missing from Roster (7)", doc)
        listed = listed_under(doc, "### GemkinMining ids missing from Roster (7)")
        self.assertEqual(sorted(listed), m["mining_extra"])

if __name__ == "__main__":
    unittest.main(verbosity=2)
