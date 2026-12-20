"""Card Audit Pass 80 round 02: each new row has the same fields as the existing rows."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass80_pin import *


class T(unittest.TestCase):
    def test_round02(self) -> None:
        for lab in NEW_LABELS:
            s = section(lab)
            self.assertTrue(s, lab)
            for field in ("**Question:**", "**Options:**", "**Real numbers:**", "**If we do nothing:**", "**Recommendation:**"):
                self.assertIn(field, s, lab + " missing " + field)

if __name__ == "__main__":
    unittest.main(verbosity=2)
