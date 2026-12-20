"""B hide keeps the same card list and slots for return"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass73_pin import *

class T(unittest.TestCase):
    def test_b_show_again_slots(self) -> None:
        doc_text(self)
        e2e_text(self)
        src = e2e_text(self)
        self.assertIn("hide_with_b", src)
        r = e2e_run()
        out = r.stdout
        self.assertIn("STEP 7 OK hide_with_b", out)
        self.assertIn("cards kept", out)
        self.assertEqual(r.returncode, 0, r.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)
