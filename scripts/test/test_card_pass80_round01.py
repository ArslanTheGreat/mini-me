"""Card Audit Pass 80 round 01: existing sixteen rows stay numbered 1 to 16 and seven new labels are appended 17 to 23."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass80_pin import *


class T(unittest.TestCase):
    def test_round01(self) -> None:
        labs = labels()
        self.assertEqual(labs[:16], OLD_LABELS)
        self.assertEqual(labs[16:23], NEW_LABELS)
        self.assertEqual(labs[23:], ["PARSE-MOVE", "MOVE-LAYER", "LIVE-PARTY", "GEMKIN-MAP", "MINING-DUP", "UNUSED-SET", "TEXT-NPC-1", "TEXT-NPC-2", "TEXT-NPC-3", "TEXT-NPC-4", "ROSTER-1", "ROSTER-2", "ROSTER-3", "ROSTER-4"])
        self.assertEqual(len(labs), 37)
        doc = txt(DOC)
        for n, lab in enumerate(OLD_LABELS, 1):
            self.assertRegex(doc, r"(?m)^## %d\. %s - " % (n, lab))
        for n, lab in enumerate(NEW_LABELS, 17):
            self.assertRegex(doc, r"(?m)^## %d\. %s - " % (n, lab))

if __name__ == "__main__":
    unittest.main(verbosity=2)
