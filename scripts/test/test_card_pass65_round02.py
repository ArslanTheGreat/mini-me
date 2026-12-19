"""Target 1 reports exact coordinates for every one of the 29 non-mine spots."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass65_pin import *

class T(unittest.TestCase):
    def test_29_spots_coords(self) -> None:
        doc = report_text(self)
        spots = report_spots(doc)
        self.assertEqual(set(spots), {s["id"] for s in NON_MINE})
        for s in NON_MINE:
            line = spots[s["id"]]
            self.assertIn(fmt_pos(s), line, s["id"])
            self.assertIn("on floor OK", line, s["id"])
            self.assertIn("clear OK", line, s["id"])
        self.assertNotIn("cave` |", "\n".join(spots.values()))
        self.assertNotIn("deep` |", "\n".join(spots.values()))

if __name__ == "__main__":
    unittest.main(verbosity=2)
