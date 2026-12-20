"""Card Audit Pass 80 round 05: each new question is one plain line and asks Arslan what to pick."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass80_pin import *


class T(unittest.TestCase):
    def test_round05(self) -> None:
        for lab in NEW_LABELS:
            s = section(lab)
            q = s[s.index("**Question:**"):s.index("**Options:**")].strip()
            self.assertIn("?", q, lab)
            self.assertLess(len(q.splitlines()), 4, lab)

if __name__ == "__main__":
    unittest.main(verbosity=2)
