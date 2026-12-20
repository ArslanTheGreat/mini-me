"""checker reports wrong aspect"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass75_pin import *

class T(unittest.TestCase):
    def test_round10(self) -> None:
        with tempfile.TemporaryDirectory(prefix="card75-aspect-") as d:
            folder = Path(d)
            full_folder(folder)
            write_art(folder, "ysolde", 200, 200)
            r = run_checker(d)
            self.assertEqual(r.returncode, 1, r.stderr)
            self.assertRegex(r.stdout, r"WRONG ASPECT ysolde\.jpg\b")
            self.assertIn("CARD ART CHECK: FAIL", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
