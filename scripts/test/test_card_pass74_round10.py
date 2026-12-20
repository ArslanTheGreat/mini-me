"""Current doc has exact status command"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass74_pin import *

class T(unittest.TestCase):
    def test_current_has_exact_command(self) -> None:
        doc_text(self)
        current = read(CURRENT)
        self.assertIn(COMMAND, current)


if __name__ == "__main__":
    unittest.main(verbosity=2)
