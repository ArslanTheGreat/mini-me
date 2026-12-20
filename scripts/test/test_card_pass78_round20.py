"""Pass 78 round 20: close-out rows, queue, where, handoff, board heading and captures carry pass 78."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass78_pin import *

class T(unittest.TestCase):
    def test_closeout(self) -> None:
        ledger = read(LEDGER)
        self.assertGreaterEqual(ledger.count("card audit pass 78"), 20, "20 TEST ONLY pass 78 ledger rows are required")
        for path in (WHERE, QUEUE):
            text = read(path)
            self.assertIn("Pass 78", text, path.name)
            self.assertIn("card_art_ids_apply.py", text, path.name)
        board = read(BOARD)
        head = board[board.index("### "):board.index("### ") + 1400]
        self.assertIn("FROM: BUCK", head)
        self.assertIn("claim", head.lower())
        self.assertTrue("pass 78" in head.lower() or "pass 79" in head.lower(), "newest FROM BUCK heading must carry pass 78 or a later card pass")
        for name in ("upload.log", "apply-dry.log", "apply.log", "coverage.log", "fallback-proof.log",
                     "status.log", "focused.log", "proof-ledger.log", "queue.log", "merge-heading.log"):
            self.assertTrue((CAPTURES / name).is_file(), f"captures/card-audit-pass78/{name} must exist")

if __name__ == "__main__":
    unittest.main(verbosity=2)
