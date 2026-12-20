"""checker exists, runs on repo asset folder, writes nothing there"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass75_pin import *

class T(unittest.TestCase):
    def test_round06(self) -> None:
        checker_text(self)
        before = sorted(p.name for p in ASSETS.iterdir())
        r = run_checker(str(ASSETS))
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertIn("CARD ART CHECK: FAIL", r.stdout)
        after = sorted(p.name for p in ASSETS.iterdir())
        self.assertEqual(before, after)
        self.assertEqual(after, ["README.txt"], "do not add anything under assets/card-art")


if __name__ == "__main__":
    unittest.main(verbosity=2)
