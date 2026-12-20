"""checker reads width, height and max bytes from CardArt constants"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass76_pin import *

class T(unittest.TestCase):
    def test_round14(self) -> None:
        src = checker_text(self)
        self.assertIn("def load_limits", src)
        self.assertIn("CardArt.ART_MAX_BYTES", src)
        self.assertIn("CardArt.W", src)
        self.assertIn("CardArt.H", src)
        r = run_checker(str(ASSETS))
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertIn("CARD ART CHECK: FAIL", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
