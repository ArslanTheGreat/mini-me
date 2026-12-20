"""Target 3 report names exact NPC avoidance constants and edits nothing outside lane."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass70_pin import *

class T(unittest.TestCase):
    def test_report_target3(self) -> None:
        doc = report_text(self)
        for token in ("NPC_CLEARANCE", "4.5", "NPC_NEAR", "14", "HG_TalkPrompt", "TalkPrompt", "report only"):
            self.assertIn(token.lower(), doc.lower())
        self.assertIn("edit nothing outside", doc.lower())
        self.assertIn("GirlCompanions.luau", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
