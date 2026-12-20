"""Target 2 records repeat suite result and flake finding"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass73_pin import *

class T(unittest.TestCase):
    def test_suite_flake_statement(self) -> None:
        doc = doc_text(self)
        low = doc.lower()
        self.assertIn("twice", low)
        self.assertIn("same", low)
        self.assertIn("flake", low)
        self.assertIn("target 2", low)
        self.assertIn("full card suite", low)
        self.assertTrue((CAPTURES / "suite-compare.log").is_file())
        r = e2e_run()
        self.assertEqual(r.returncode, 0, r.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)
