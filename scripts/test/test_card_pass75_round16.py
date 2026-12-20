"""lane status command shows art contract and checker command next to it"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass75_pin import *

class T(unittest.TestCase):
    def test_round16(self) -> None:
        r = run_status()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("CARD LANE STATUS: OK", r.stdout)
        self.assertIn("ART CONTRACT: docs/CARD-ART-CONTRACT.md", r.stdout)
        self.assertIn("python3 scripts/test/card_art_check.py", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
