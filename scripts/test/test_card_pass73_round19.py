"""Captures exist and outside-lane notes reported only"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass73_pin import *

class T(unittest.TestCase):
    def test_captures_and_outside_notes(self) -> None:
        doc = doc_text(self)
        for name in ("e2e.log", "suite-run1.log", "suite-run2.log", "suite-compare.log", "mirror.log", "real-proof.log"):
            self.assertTrue((CAPTURES / name).is_file(), f"captures/card-audit-pass73/{name} missing")
        e2e_log = read(CAPTURES / "e2e.log")
        for i, step in enumerate(STEPS, 1):
            self.assertIn(f"STEP {i} OK {step}", e2e_log)
        self.assertIn("ONE RUN: 9/9 steps OK in order", e2e_log)
        low = doc.lower()
        for token in ("save.hydrate", "hg_talkopen", "hud toast", "reported only"):
            self.assertIn(token, low, token)
        self.assertIn("Target 4", doc)


if __name__ == "__main__":
    unittest.main(verbosity=2)
