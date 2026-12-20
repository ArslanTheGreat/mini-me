"""duplicate mica.jpg and mica.JPG caught with both names and keep rule"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass76_pin import *

class T(unittest.TestCase):
    def test_round04(self) -> None:
        with tempfile.TemporaryDirectory(prefix="card76-dup2-") as d:
            folder = Path(d)
            full_folder(folder)
            write_art(folder, "mica", name="mica.JPG")
            r = run_checker(d)
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertRegex(r.stdout, r"DUPLICATE CASE mica\.JPG and mica\.jpg: same girl id on Windows; keep only mica\.jpg")
            self.assertIn("WRONG CASE mica.JPG: must be exactly mica.jpg", r.stdout)
            self.assertIn("CARD ART CHECK: FAIL", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
