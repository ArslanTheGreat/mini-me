"""Target 4 report covers respawn ghost copy and B hide, with exact constants and line names."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass70_pin import *

class T(unittest.TestCase):
    def test_report_target4(self) -> None:
        doc = report_text(self)
        for token in ("ghost", "B hide", "CharacterRemoving", "CharacterAdded", "enforceSingleCards", "hideAllCards", "Target 4"):
            self.assertIn(token.lower(), doc.lower())
        self.assertIn("save.hydrate", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
