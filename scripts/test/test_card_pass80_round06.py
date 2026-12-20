"""Card Audit Pass 80 round 06: each new row says what happens if Arslan does nothing."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass80_pin import *


class T(unittest.TestCase):
    def test_round06(self) -> None:
        for lab in NEW_LABELS:
            s = section(lab)
            d = s[s.index("**If we do nothing:**"):s.index("**Recommendation:**")].strip()
            self.assertGreater(len(d), 30, lab)

if __name__ == "__main__":
    unittest.main(verbosity=2)
