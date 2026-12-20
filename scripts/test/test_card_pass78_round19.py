"""Pass 78 round 19: pass report covers all four targets, no invented id and outside-lane notes."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass78_pin import *

class T(unittest.TestCase):
    def test_report_contents(self) -> None:
        doc = report_text(self)
        for token in ("Target 1", "Target 2", "Target 3", "Target 4",
                      "docs/CARD-ART-UPLOAD.md", "scripts/test/card_art_ids_apply.py",
                      "scripts/test/card_art_ids_check.py", "22/43", "21",
                      "no error", "drawn", "do not invent", "no real art file",
                      "TEST ONLY", "0 Studio Play frames", "Save.hydrate", "HG_TalkOpen", "HUD toast 16"):
            self.assertIn(token, doc, token)

if __name__ == "__main__":
    unittest.main(verbosity=2)
