"""Pass 68 report Target 1 states live keys and award key plainly with files and lines."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass68_pin import *

class T(unittest.TestCase):
    def test_report_target1_plain(self) -> None:
        doc = report_text(self)
        self.assertIn("first find really pays today", doc.lower())
        self.assertIn("shards", doc.lower())
        self.assertIn("exp", doc.lower())
        self.assertIn("key `exp`", doc.lower())
        self.assertIn("no guessing", doc.lower())
        self.assertIn("WalletLogic.luau:8", doc)
        self.assertIn("Wallet.luau:449", doc) if "Wallet.luau:449" in doc else self.assertIn("GirlCards.luau:449", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
