"""Pass captures present"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass74_pin import *

class T(unittest.TestCase):
    def test_captures_present(self) -> None:
        doc_text(self)
        for name in ("status.log", "fail-first.log", "real-proof.log"):
            self.assertTrue((CAPTURES / name).is_file(), f"captures/card-audit-pass74/{name} missing")
        self.assertIn("CARD LANE STATUS: OK", capture("status.log"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
