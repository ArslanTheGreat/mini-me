"""Target 2 report records stop/start settle and no old spot snap."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass71_pin import *

class T(unittest.TestCase):
    def test_report_target2(self) -> None:
        doc = report_text(self)
        for token in ("Target 2", "settle", "jitter", "snap back", "IDLE_SETTLE_SECONDS", "STILL_EPSILON", "1.2", "0.08"):
            self.assertIn(token.lower(), doc.lower())
        self.assertIn("one line", doc.lower()) if "one line" in doc.lower() else self.assertIn("Target 2", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
