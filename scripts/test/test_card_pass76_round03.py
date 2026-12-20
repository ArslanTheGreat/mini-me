"""duplicate id that differs only by case is caught and not double counted"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass76_pin import *

class T(unittest.TestCase):
    def test_round03(self) -> None:
        with tempfile.TemporaryDirectory(prefix="card76-dup-") as d:
            folder = Path(d)
            full_folder(folder)
            write_art(folder, "mica", name="Mica.jpg")
            r = run_checker(d)
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn("DUPLICATE CASE Mica.jpg and mica.jpg", r.stdout)
            self.assertIn("WRONG CASE Mica.jpg: must be exactly mica.jpg", r.stdout)
            self.assertEqual(r.stdout.count("OK mica.jpg:"), 1)
            self.assertNotIn("OK Mica.jpg", r.stdout)
            self.assertIn("CARD ART CHECK: FAIL", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
