"""Orphan currency guard added to default run"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass74_pin import *

class T(unittest.TestCase):
    def test_orphan_guard_collected(self) -> None:
        doc_text(self)
        src = wrapper_text(self)
        self.assertIn("card_pass68_guard", src)
        self.assertIn("test_currency_drift_guard_collected", src)
        r = status_run()
        self.assertIn("CURRENCY GUARD OK", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
