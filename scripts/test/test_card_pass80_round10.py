"""Card Audit Pass 80 round 10: fast path answer line still fits in one message and covers every label."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass80_pin import *


class T(unittest.TestCase):
    def test_round10(self) -> None:
        doc = txt(DOC)
        fast = doc[doc.index("Fast path"):doc.index("- This pass changes")]
        lines = [line for line in fast.splitlines() if "`" in line]
        self.assertEqual(len(lines), 1, fast)
        line = lines[0]
        for lab in ALL_LABELS:
            self.assertIn(lab, line, lab)
        for answer in ("TEXT-CASE A", "TEXT-BOND A", "TEXT-HINT A", "TEXT-HERIT A", "TEXT-ROLE fixed", "TEXT-DASH fixed", "TEXT-PLACE fixed"):
            self.assertIn(answer, line, answer)

if __name__ == "__main__":
    unittest.main(verbosity=2)
