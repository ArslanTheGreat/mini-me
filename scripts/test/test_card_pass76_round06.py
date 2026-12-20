"""thumbs.db and .DS_Store extras are ignored and folder still passes"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass76_pin import *

class T(unittest.TestCase):
    def test_round06(self) -> None:
        with tempfile.TemporaryDirectory(prefix="card76-junk-") as d:
            folder = Path(d)
            full_folder(folder)
            (folder / "thumbs.db").write_bytes(b"junk")
            (folder / ".DS_Store").write_bytes(b"junk")
            r = run_checker(d)
            self.assertEqual(r.returncode, 0, r.stdout)
            self.assertIn("CARD ART CHECK: OK - 43/43 files ready", r.stdout)
            self.assertNotIn("thumbs.db", r.stdout)
            self.assertNotIn(".DS_Store", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
