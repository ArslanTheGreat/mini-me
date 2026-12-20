"""Card Audit Pass 80 round 15: new rows stay readable in order after SHAPE and before the where-they-came-from note."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass80_pin import *


class T(unittest.TestCase):
    def test_round15(self) -> None:
        doc = txt(DOC)
        shape = doc.index("## 16. SHAPE")
        first = doc.index("## 17. TEXT-CASE")
        last = doc.index("## 23. TEXT-HERIT")
        where = doc.index("## Where these came from")
        self.assertLess(shape, first)
        self.assertLess(first, last)
        self.assertLess(last, where)

if __name__ == "__main__":
    unittest.main(verbosity=2)
