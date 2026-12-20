"""Target 1 single ordered end-to-end script exists"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass73_pin import *

class T(unittest.TestCase):
    def test_e2e_script_order(self) -> None:
        doc = doc_text(self)
        src = e2e_text(self)
        for step in STEPS:
            self.assertIn(step, src, step)
        self.assertIn('STEPS = ["cold_boot", "page_open", "filter_switch", "take_find", "reveal", "party_swap", "hide_with_b", "persist", "rejoin"]', src)
        self.assertIn("ONE RUN", src)
        self.assertIn("Target 1", doc)


if __name__ == "__main__":
    unittest.main(verbosity=2)
