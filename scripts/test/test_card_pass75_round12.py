"""checker reports anything that is not a real image file"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass75_pin import *

class T(unittest.TestCase):
    def test_round12(self) -> None:
        with tempfile.TemporaryDirectory(prefix="card75-corrupt-") as d:
            folder = Path(d)
            full_folder(folder)
            (folder / "kit.jpg").write_bytes(b"this is not an image")
            good = make_jpeg(132, 200)
            (folder / "bree.jpg").write_bytes(good[: len(good) // 2])
            r = run_checker(d)
            self.assertEqual(r.returncode, 1, r.stderr)
            self.assertRegex(r.stdout, r"NOT IMAGE kit\.jpg\b")
            self.assertRegex(r.stdout, r"NOT IMAGE bree\.jpg\b")
            self.assertIn("CARD ART CHECK: FAIL", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
