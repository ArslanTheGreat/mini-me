"""checker enforces the 512 KB boundary from CardArt constants"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass76_pin import *

class T(unittest.TestCase):
    def test_round15(self) -> None:
        self.assertIn("ART_MAX_BYTES", checker_text(self))
        with tempfile.TemporaryDirectory(prefix="card76-max-") as d:
            folder = Path(d)
            full_folder(folder)
            base = make_jpeg(132, 200)
            pad = MAX_BYTES - len(base)
            (folder / "mica.jpg").write_bytes(make_jpeg(132, 200, extra=b"\x00" * pad))
            self.assertEqual((folder / "mica.jpg").stat().st_size, MAX_BYTES)
            ok = run_checker(d)
            self.assertEqual(ok.returncode, 0, ok.stdout)
            (folder / "mica.jpg").write_bytes(make_jpeg(132, 200, extra=b"\x00" * (pad + 1)))
            bad = run_checker(d)
            self.assertEqual(bad.returncode, 1, bad.stdout)
            self.assertIn("TOO LARGE mica.jpg", bad.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
