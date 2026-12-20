"""TEST ONLY close-out and one-command status passes"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass74_pin import *

class T(unittest.TestCase):
    def test_test_only_and_wrapper_runs(self) -> None:
        doc = doc_text(self)
        for token in ("TEST ONLY", "0 Studio Play frames", "no Studio writes", "no save", "no publish"):
            self.assertIn(token, doc)
        r = status_run()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("CARD LANE STATUS: OK", r.stdout)
        self.assertTrue(capture("scratch-broken.log"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
