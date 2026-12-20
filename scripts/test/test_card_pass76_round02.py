"""wrong-case extension mica.JPG is caught with a clear message"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass76_pin import *

class T(unittest.TestCase):
    def test_round02(self) -> None:
        with tempfile.TemporaryDirectory(prefix="card76-ext-") as d:
            folder = Path(d)
            full_folder(folder)
            (folder / "mica.jpg").rename(folder / "mica.JPG")
            r = run_checker(d)
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn("WRONG CASE mica.JPG: must be exactly mica.jpg", r.stdout)
            self.assertNotIn("OK mica.JPG", r.stdout)
            self.assertIn("CARD ART CHECK: FAIL", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
