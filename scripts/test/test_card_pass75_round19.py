"""scratch proof capture shows each problem reported and repo assets untouched"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass75_pin import *

class T(unittest.TestCase):
    def test_round19(self) -> None:
        cap = capture("scratch.log")
        self.assertTrue(cap, "captures/card-audit-pass75/scratch.log must exist")
        for token in ("OK mica.jpg", "WRONG NAME orla_art.jpg", "WRONG ASPECT ines.jpg",
                      "NOT IMAGE kit.jpg", "MISSING ", "CARD ART CHECK: FAIL"):
            self.assertIn(token, cap)
        names = sorted(p.name for p in ASSETS.iterdir())
        self.assertEqual(names, ["README.txt"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
