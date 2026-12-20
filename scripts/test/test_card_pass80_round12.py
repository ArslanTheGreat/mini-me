"""Card Audit Pass 80 round 12: a short contents line at the top links every label to its row."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass80_pin import *


class T(unittest.TestCase):
    def test_round12(self) -> None:
        doc = txt(DOC)
        self.assertIn("**Contents:**", doc)
        contents = doc[doc.index("**Contents:**"):doc.index("## One screen summary")]
        for lab in ALL_LABELS:
            self.assertIn("[%s](#%s)" % (lab, lab), contents, lab)
        self.assertLess(doc.index("**Contents:**"), doc.index("## 1. CURVE"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
