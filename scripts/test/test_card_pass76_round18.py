"""scratch proof capture shows wrong case, duplicate case, extras ignored and both summaries"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass76_pin import *

class T(unittest.TestCase):
    def test_round18(self) -> None:
        cap = capture("scratch.log")
        self.assertTrue(cap, "captures/card-audit-pass76/scratch.log must exist")
        for token in ("WRONG CASE Mica.jpg: must be exactly mica.jpg",
                      "DUPLICATE CASE Mica.jpg and mica.jpg",
                      "CARD ART CHECK: FAIL"):
            self.assertIn(token, cap)
        clean = capture("extras-ok.log")
        self.assertTrue(clean, "captures/card-audit-pass76/extras-ok.log must exist")
        self.assertIn("CARD ART CHECK: OK - 43/43 files ready", clean)
        self.assertNotIn("WRONG NAME", clean)


if __name__ == "__main__":
    unittest.main(verbosity=2)
