"""extra system junk in mixed case is ignored too"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass76_pin import *

class T(unittest.TestCase):
    def test_round09(self) -> None:
        with tempfile.TemporaryDirectory(prefix="card76-junk2-") as d:
            folder = Path(d)
            full_folder(folder)
            for name in ("Thumbs.db", ".ds_store", "DESKTOP.INI"):
                (folder / name).write_bytes(b"junk")
            r = run_checker(d)
            self.assertEqual(r.returncode, 0, r.stdout)
            self.assertIn("CARD ART CHECK: OK - 43/43 files ready", r.stdout)
            self.assertNotIn("WRONG NAME", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
