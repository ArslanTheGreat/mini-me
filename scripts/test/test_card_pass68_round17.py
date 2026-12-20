"""Pass 68 report Target 2 proof covers live key, HUD path and old save."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass68_pin import *

class T(unittest.TestCase):
    def test_report_target2(self) -> None:
        doc = report_text(self)
        self.assertIn("real live key", doc.lower())
        self.assertIn("same path the hud reads", doc.lower())
        self.assertIn("save written before the rename", doc.lower())
        self.assertIn("w_exp", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
