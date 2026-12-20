"""Card Audit Pass 80 round 20: close-out: report, captures, 20 TEST ONLY ledger rows, queue, handoff, where, current, count mirror and heading carry pass 80."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass80_pin import *


class T(unittest.TestCase):
    def test_round20(self) -> None:
        self.assertTrue(REPORT.is_file(), "docs/CARD-AUDIT-PASS80.md must exist")
        ledger = txt(LEDGER)
        rows = [line for line in ledger.splitlines() if line.startswith("| card audit pass 80 |")]
        self.assertGreaterEqual(len(rows), 20, len(rows))
        for line in rows:
            self.assertIn("TEST ONLY", line)
        self.assertTrue(any("| 20 |" in line for line in rows), rows[-1] if rows else "")
        for path in (QUEUE, BUCK, CURRENT, WHERE):
            self.assertIn("Pass 80", txt(path), path.name)
        board = txt(BOARD)
        first = board[board.index("### ["):]
        head = first.split("\n\n")[0] + "\n\n" + (first.split("\n\n")[1] if "\n\n" in first else "")
        self.assertIn("FROM: BUCK", head)
        self.assertIn("CST", head.splitlines()[0])
        self.assertIn("pass 80", first.lower())
        self.assertIn("OWNER-DECISIONS.md", first[:1600])
        for name in ("README.md", "fail-first.log", "focused.log", "proof-ledger.log", "queue.log", "merge-heading.log"):
            self.assertTrue((CAPTURES / name).is_file(), f"captures/card-audit-pass80/{name} must exist")
        self.assertIn("11258", txt(README).splitlines()[20:35][0] if False else txt(README))

if __name__ == "__main__":
    unittest.main(verbosity=2)
