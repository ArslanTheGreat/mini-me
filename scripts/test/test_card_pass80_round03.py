"""Card Audit Pass 80 round 03: each new row gives at least two lettered options and a one-line recommendation."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass80_pin import *


class T(unittest.TestCase):
    def test_round03(self) -> None:
        for lab in NEW_LABELS:
            s = section(lab)
            self.assertIn("A =", s, lab)
            self.assertIn("B =", s, lab)
            rec = s[s.index("**Recommendation:**"):]
            self.assertTrue(len(rec.strip()) > 10, lab)

if __name__ == "__main__":
    unittest.main(verbosity=2)
