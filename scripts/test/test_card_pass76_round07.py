"""png next to jpg and stray notes.txt are ignored and not counted"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass76_pin import *

class T(unittest.TestCase):
    def test_round07(self) -> None:
        with tempfile.TemporaryDirectory(prefix="card76-extra-") as d:
            folder = Path(d)
            full_folder(folder)
            (folder / "mica.png").write_bytes(b"png extra")
            (folder / "notes.txt").write_text("artist notes", encoding="utf-8")
            r = run_checker(d)
            self.assertEqual(r.returncode, 0, r.stdout)
            self.assertIn("CARD ART CHECK: OK - 43/43 files ready", r.stdout)
            self.assertNotIn("mica.png", r.stdout)
            self.assertNotIn("notes.txt", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
