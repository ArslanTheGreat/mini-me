"""Pass 63 round 12: extra GemkinPools map girls are reported against the roster."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass63_pin import *

class T(unittest.TestCase):
    def test_pool_map_extras_reported(self) -> None:
        m = data_mismatches()
        self.assertEqual(m["map_extra"], ["nessagill", "orieltallow", "tamwick"])
        self.assertEqual(m["pool_extra"], [])
        doc = report_text(self)
        self.assertIn("### GemkinPools map girls missing from Roster (3)", doc)
        listed = listed_under(doc, "### GemkinPools map girls missing from Roster (3)")
        self.assertEqual(sorted(listed), m["map_extra"])

if __name__ == "__main__":
    unittest.main(verbosity=2)
