"""Pickaxe feel pass 116 round 01: doc exists with title, TEST ONLY and 225 count (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pass116_pin import *

class PickaxeFeelPass116Round01Test(unittest.TestCase):

    def test_round01(self):
        self.assertTrue(DOC.is_file(), "docs/UNUSED-MODULES.md missing")
        d = txt(DOC)
        self.assertIn("Unused Modules", d)
        self.assertIn("Pass 116", d)
        self.assertIn("TEST ONLY", d)
        self.assertIn("225", d)

if __name__ == "__main__":
    unittest.main(verbosity=2)
