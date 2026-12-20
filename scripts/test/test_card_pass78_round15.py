"""Pass 78 round 15: scratch fallback proof shows a no-id girl draws the card with no error."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass78_pin import *

class T(unittest.TestCase):
    def test_fallback_scratch_capture(self) -> None:
        text = capture("fallback-proof.log")
        self.assertTrue(text, "captures/card-audit-pass78/fallback-proof.log must hold the scratch fallback proof")
        low = text.lower()
        self.assertIn("/tmp/card-art-pass78-scratch", low)
        self.assertIn("sable", low)
        self.assertIn("hasPicture", text)
        self.assertIn("false", low)
        self.assertIn("artMode", text)
        self.assertIn("drawn", low)
        self.assertIn("no error", low)
        self.assertIn("FALLBACK PROOF OK", text)

if __name__ == "__main__":
    unittest.main(verbosity=2)
