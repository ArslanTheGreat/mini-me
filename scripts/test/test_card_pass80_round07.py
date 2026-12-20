"""Card Audit Pass 80 round 07: each new row is classified as taste or plain fault and open or fixed."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass80_pin import *


class T(unittest.TestCase):
    def test_round07(self) -> None:
        doc = txt(DOC)
        for lab in NEW_LABELS:
            m = re.search(r"(?m)^## \d+\. " + re.escape(lab) + r" - .*$", doc)
            self.assertTrue(m, lab)
            head = m.group(0)
            self.assertRegex(head, r"\((Taste, can wait|Plain fault fix, no decision needed, fixed)\)$", lab)

if __name__ == "__main__":
    unittest.main(verbosity=2)
