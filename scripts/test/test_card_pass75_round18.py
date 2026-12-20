"""CURRENT-STATE has exact checker command and contract path"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass75_pin import *

class T(unittest.TestCase):
    def test_round18(self) -> None:
        text = read(CURRENT)
        self.assertIn("docs/CARD-ART-CONTRACT.md", text)
        self.assertIn(CHECK_COMMAND, text)
        self.assertIn(STATUS_COMMAND, text)


if __name__ == "__main__":
    unittest.main(verbosity=2)
