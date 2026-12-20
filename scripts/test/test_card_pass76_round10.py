"""wrong jpg name is still caught while non-jpg extras are ignored"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass76_pin import *

class T(unittest.TestCase):
    def test_round10(self) -> None:
        with tempfile.TemporaryDirectory(prefix="card76-wrong-") as d:
            folder = Path(d)
            full_folder(folder)
            write_art(folder, "mica", name="mica_art.jpg")
            (folder / "notes.txt").write_text("artist notes", encoding="utf-8")
            r = run_checker(d)
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn("WRONG NAME mica_art.jpg", r.stdout)
            self.assertNotIn("WRONG NAME notes.txt", r.stdout)
            self.assertIn("CARD ART CHECK: FAIL", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
