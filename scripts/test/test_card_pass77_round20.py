"""Pass 77 round 20: close-out rows, queue, where, board heading and docs carry pass 77."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass77_pin import *

class T(unittest.TestCase):
    def test_closeout(self) -> None:
        ledger = read(LEDGER)
        self.assertGreaterEqual(ledger.count("pass 77"), 20, "20 TEST ONLY pass 77 ledger rows are required")
        self.assertIn("TEST ONLY", ledger[ledger.index("pass 77"):ledger.index("pass 77") + 8000])
        for path in (WHERE, QUEUE):
            text = read(path)
            self.assertIn("Pass 77", text, path.name)
            self.assertIn("card_art_install.py", text, path.name)
        board = read(BOARD)
        head = board[board.index("### "):board.index("### ") + 1200]
        self.assertIn("FROM: BUCK", head)
        self.assertIn("claim", head.lower())
        self.assertTrue("pass 77" in head.lower() or "pass 78" in head.lower() or "pass 79" in head.lower(), "newest FROM BUCK heading must carry pass 77 or a later card pass")

if __name__ == "__main__":
    unittest.main(verbosity=2)
