"""Card Audit Pass 80 round 18: open rows block-wait split is right and no fixed label is in the fast path answer list as open."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass80_pin import *


class T(unittest.TestCase):
    def test_round18(self) -> None:
        s = summary()
        for lab in FIXED_LABELS:
            self.assertNotIn(lab, s[s.index("**Block work now"):s.index("**Can wait")], lab)
            wait = s[s.index("**Can wait"):s.index("\n", s.index("**Can wait"))]
            self.assertNotIn(lab, wait, lab)
        for lab in OPEN_NEW:
            wait = s[s.index("**Can wait"):s.index("\n", s.index("**Can wait"))]
            self.assertIn(lab, wait, lab)

if __name__ == "__main__":
    unittest.main(verbosity=2)
