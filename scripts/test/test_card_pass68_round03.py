"""Target 1 report names the exact award key, files and lines, and says it pays EXP not Glimmer."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass68_pin import *

class T(unittest.TestCase):
    def test_report_target1_award_key_lines(self) -> None:
        doc = report_text(self)
        self.assertIn("`exp`", doc)
        self.assertIn("25 shards", doc.lower())
        self.assertIn("3 exp", doc.lower())
        self.assertIn("glimmer", doc.lower())
        self.assertIn("Wallet.luau", doc)
        self.assertIn("Save.luau", doc)
        self.assertIn("HudClient.luau", doc)
        self.assertIn("GirlCards.luau", doc)
        for num in ("15", "66", "118", "153", "50", "449"):
            self.assertIn(num, doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
