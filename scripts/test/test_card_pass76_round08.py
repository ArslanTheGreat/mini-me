"""missing jpg is still missing when a png and notes are present"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass76_pin import *

class T(unittest.TestCase):
    def test_round08(self) -> None:
        with tempfile.TemporaryDirectory(prefix="card76-miss-") as d:
            folder = Path(d)
            full_folder(folder)
            (folder / "mica.jpg").unlink()
            (folder / "mica.png").write_bytes(b"png extra")
            (folder / "notes.txt").write_text("artist notes", encoding="utf-8")
            r = run_checker(d)
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn("MISSING mica.jpg", r.stdout)
            self.assertIn("CARD ART CHECK: FAIL", r.stdout)
            self.assertNotIn("WRONG NAME mica.png", r.stdout)
            self.assertNotIn("WRONG NAME notes.txt", r.stdout)
            self.assertNotIn("OK mica.png", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
