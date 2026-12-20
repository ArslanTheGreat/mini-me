"""Pickaxe feel pass 116 round 19: close-out docs, queue, board, ledger and captures carry pass 116 (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pass116_pin import *

class PickaxeFeelPass116Round19Test(unittest.TestCase):

    def test_round19(self):
        self.assertTrue(DOC.is_file(), "docs/UNUSED-MODULES.md missing")
        for p in (BUCK, CURRENT, WHERE, QUEUE):
            self.assertIn("Pass 116", txt(p))
        board = txt(BOARD)
        first = board[board.index("### ["):]
        head = first.splitlines()[0]
        self.assertIn("FROM: BUCK", head)
        self.assertIn("CST", head)
        self.assertIn("pass 116", first[:1800].lower())
        rows = [l for l in txt(LEDGER).splitlines() if l.startswith("| pickaxe feel pass 116 |")]
        self.assertEqual(len(rows), 20)
        self.assertTrue(all("TEST ONLY" in r for r in rows))
        self.assertTrue(all("UNUSED-MODULES.md" in r for r in rows))
        for name in ("fail-first.txt", "tests.txt"):
            self.assertTrue((CAP / "logs" / name).is_file(), name)

if __name__ == "__main__":
    unittest.main(verbosity=2)
