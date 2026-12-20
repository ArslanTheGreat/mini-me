"""Scratch broken-pair failure and restored pass logs exist"""
from __future__ import annotations
import os, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass74_pin import *

class T(unittest.TestCase):
    def test_scratch_logs_exist(self) -> None:
        doc_text(self)
        if os.environ.get("CARD74_SCRATCH_RUN") == "1":
            return
        broken = capture("scratch-broken.log")
        restored = capture("scratch-restored.log")
        self.assertTrue(broken, "captures/card-audit-pass74/scratch-broken.log missing")
        self.assertTrue(restored, "captures/card-audit-pass74/scratch-restored.log missing")
        self.assertIn("FAILED", broken)
        self.assertIn("OK", restored)
        self.assertNotIn("FAILED", restored.splitlines()[-1] if restored.splitlines() else "")


if __name__ == "__main__":
    unittest.main(verbosity=2)
