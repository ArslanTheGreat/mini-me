"""Orphan end-to-end script added to default run and listed"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass74_pin import *

class T(unittest.TestCase):
    def test_orphan_e2e_collected(self) -> None:
        doc = doc_text(self)
        src = wrapper_text(self)
        self.assertIn("card_pass73_e2e", src)
        self.assertIn("test_e2e_run_collected", src)
        self.assertIn("card_pass73_e2e.py", doc)
        self.assertIn("card_pass68_guard.py", doc)


if __name__ == "__main__":
    unittest.main(verbosity=2)
