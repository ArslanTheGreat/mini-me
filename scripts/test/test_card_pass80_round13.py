"""Card Audit Pass 80 round 13: every contents link has a matching anchor above its row."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass80_pin import *


class T(unittest.TestCase):
    def test_round13(self) -> None:
        doc = txt(DOC)
        for lab in ALL_LABELS:
            anchor = '<a id="%s"></a>' % lab
            self.assertIn(anchor, doc, lab)
            m = __import__("re").search(r"(?m)^## \d+\. %s - " % __import__("re").escape(lab), doc)
            self.assertTrue(m, lab)
            self.assertLess(doc.index(anchor), m.start(), lab)

if __name__ == "__main__":
    unittest.main(verbosity=2)
