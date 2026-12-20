"""Pass 77 round 17: pass report covers all four targets, the map answer and outside-lane notes."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass77_pin import *

class T(unittest.TestCase):
    def test_report_contents(self) -> None:
        doc = report_text(self)
        for token in ("Target 1", "Target 2", "Target 3", "Target 4",
                      "scripts/test/card_art_install.py", "projects/hidden-gems/assets/card-art/",
                      "Rollback", "rollback", "hasPicture", "watchPicture", "TEST ONLY",
                      "0 Studio Play frames", "Save.hydrate", "HG_TalkOpen", "HUD toast 16"):
            self.assertIn(token, doc, token)

if __name__ == "__main__":
    unittest.main(verbosity=2)
