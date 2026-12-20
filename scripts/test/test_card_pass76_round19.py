"""pass 76 doc records all targets, TEST ONLY, outside-lane notes and target 4 already correct"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass76_pin import *

class T(unittest.TestCase):
    def test_round19(self) -> None:
        doc = doc_text(self)
        for token in ("Target 1", "Target 2", "Target 3", "Target 4", "Target 4 already correct",
                      "WRONG CASE", "DUPLICATE CASE", "thumbs.db", ".DS_Store", "notes.txt",
                      "ART_MAX_BYTES", "33:50", "512 KB", "scratch",
                      "TEST ONLY", "0 Studio Play frames", "no Studio writes", "no save", "no publish",
                      "Save.hydrate", "HG_TalkOpen", "16 against server 14"):
            self.assertIn(token, doc)
        self.assertIn("CARD ART CHECK: FAIL", doc)
        self.assertIn("CARD ART CHECK: OK", doc)


if __name__ == "__main__":
    unittest.main(verbosity=2)
