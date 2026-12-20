"""checker fails cleanly with no folder or a missing folder"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass75_pin import *

class T(unittest.TestCase):
    def test_round15(self) -> None:
        r = run_checker(None)
        self.assertEqual(r.returncode, 1)
        self.assertIn("CARD ART CHECK: FAIL", r.stdout)
        r = run_checker("/tmp/card75-does-not-exist-xyz")
        self.assertEqual(r.returncode, 1)
        self.assertIn("CARD ART CHECK: FAIL", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
