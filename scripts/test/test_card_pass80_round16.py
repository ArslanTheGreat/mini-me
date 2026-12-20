"""Card Audit Pass 80 round 16: three plain consistency labels are marked no decision needed, fixed."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass80_pin import *


class T(unittest.TestCase):
    def test_round16(self) -> None:
        doc = txt(DOC)
        for lab in FIXED_LABELS:
            s = section(lab)
            self.assertIn("**No decision needed, fixed:**", s, lab)
            self.assertNotIn("**Recommendation:** **", s.split("**No decision needed")[0], lab)
            self.assertRegex(doc, r"(?m)^## \d+\. %s - .*\(Plain fault fix, no decision needed, fixed\)$" % __import__("re").escape(lab))

if __name__ == "__main__":
    unittest.main(verbosity=2)
