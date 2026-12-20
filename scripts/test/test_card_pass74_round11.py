"""Pass doc shows the status command output"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass74_pin import *

class T(unittest.TestCase):
    def test_doc_shows_status_output(self) -> None:
        doc = doc_text(self)
        cap = capture("status.log")
        self.assertTrue(cap)
        self.assertIn("CARD LANE STATUS: OK", cap)
        for name, _, _, _ in mirror_pairs():
            self.assertIn(f"PAIR {name}: SAME", cap)
        self.assertIn("CARD LANE STATUS: OK", doc)
        self.assertIn("DRIFT GUARD OK", doc)
        self.assertIn("CURRENCY GUARD OK", doc)
        self.assertIn("COUNT MIRROR", doc)


if __name__ == "__main__":
    unittest.main(verbosity=2)
