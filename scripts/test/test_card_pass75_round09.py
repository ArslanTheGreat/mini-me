"""checker reports wrong file names"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass75_pin import *

class T(unittest.TestCase):
    def test_round09(self) -> None:
        with tempfile.TemporaryDirectory(prefix="card75-name-") as d:
            folder = Path(d)
            full_folder(folder)
            write_art(folder, "sable", name="sable_art.jpg")
            r = run_checker(d)
            self.assertEqual(r.returncode, 1, r.stderr)
            self.assertRegex(r.stdout, r"WRONG NAME sable_art\.jpg\b")
            self.assertIn("CARD ART CHECK: FAIL", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
