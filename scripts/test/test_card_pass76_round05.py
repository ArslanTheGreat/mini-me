"""duplicate Orla.jpg and orla.jpg caught for another girl"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass76_pin import *

class T(unittest.TestCase):
    def test_round05(self) -> None:
        with tempfile.TemporaryDirectory(prefix="card76-dup3-") as d:
            folder = Path(d)
            full_folder(folder)
            write_art(folder, "orla", name="Orla.jpg")
            r = run_checker(d)
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn("DUPLICATE CASE Orla.jpg and orla.jpg", r.stdout)
            self.assertIn("WRONG CASE Orla.jpg: must be exactly orla.jpg", r.stdout)
            self.assertIn("CARD ART CHECK: FAIL", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
