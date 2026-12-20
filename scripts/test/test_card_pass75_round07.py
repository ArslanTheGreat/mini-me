"""checker passes a folder with all 43 perfect files"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass75_pin import *

class T(unittest.TestCase):
    def test_round07(self) -> None:
        checker_text(self)
        with tempfile.TemporaryDirectory(prefix="card75-perfect-") as d:
            full_folder(Path(d))
            r = run_checker(d)
            self.assertEqual(r.returncode, 0, r.stderr + r.stdout)
            self.assertIn("CARD ART CHECK: OK", r.stdout)
            self.assertIn("43/43", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
