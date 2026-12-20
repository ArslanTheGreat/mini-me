"""Pass doc records scratch broken pair failure and restored pass"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass74_pin import *

class T(unittest.TestCase):
    def test_doc_scratch_broken_pair_proof(self) -> None:
        doc = doc_text(self)
        self.assertIn("Target 3", doc)
        low = doc.lower()
        self.assertIn("scratch", low)
        self.assertIn("failed", low)
        self.assertIn("restored", low)
        self.assertIn("passed", low)


if __name__ == "__main__":
    unittest.main(verbosity=2)
