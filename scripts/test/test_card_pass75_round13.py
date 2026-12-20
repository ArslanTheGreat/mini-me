"""checker reports a file larger than 512 KB"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass75_pin import *

class T(unittest.TestCase):
    def test_round13(self) -> None:
        with tempfile.TemporaryDirectory(prefix="card75-large-") as d:
            folder = Path(d)
            full_folder(folder)
            (folder / "mica.jpg").write_bytes(make_jpeg(132, 200, extra=b"\x00" * (600 * 1024)))
            r = run_checker(d)
            self.assertEqual(r.returncode, 1, r.stderr)
            self.assertRegex(r.stdout, r"TOO LARGE mica\.jpg\b")
            self.assertIn("CARD ART CHECK: FAIL", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
